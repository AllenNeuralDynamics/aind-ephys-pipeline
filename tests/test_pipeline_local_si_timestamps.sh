# test the job dispatch timestamps_strategy (skip/reset/drop) on a recording with faulty timestamps
NXF_VERSION="25.04.1"
ARGS="$@"

SCRIPT_PATH="$(realpath "$0")"
SAMPLE_DATASET_PATH="$(realpath $(dirname "$SCRIPT_PATH")/sample_dataset)"
PIPELINE_PATH="$(realpath $(dirname "$SCRIPT_PATH")/..)"

python $SAMPLE_DATASET_PATH/create_test_spikeinterface.py --faulty-timestamps
DATA_PATH="$SAMPLE_DATASET_PATH/spikeinterface_timestamps"

if [ -f "$PIPELINE_PATH/pipeline/nextflow_local_custom.config" ]; then
    CONFIG_FILE="$PIPELINE_PATH/pipeline/nextflow_local_custom.config"
else
    CONFIG_FILE="$PIPELINE_PATH/pipeline/nextflow_local.config"
fi
echo "Using config file: $CONFIG_FILE"

declare -A CHECKS=(
    [skip]="--num-streams 2 --num-success 2 --num-nwb 2 --check-timestamps faulty"
    [reset]="--num-streams 2 --num-success 2 --num-nwb 2 --check-timestamps valid"
    [drop]="--num-streams 1 --num-success 1 --num-nwb 1 --check-timestamps valid"
)
STATUS=0
for STRATEGY in skip reset drop; do
    RESULTS_PATH="$SAMPLE_DATASET_PATH/spikeinterface_timestamps_${STRATEGY}_results"
    PARAMS_FILE="$PIPELINE_PATH/.github/workflows/params_files/params_test_si_timestamps_${STRATEGY}.json"
    NXF_VER=$NXF_VERSION DATA_PATH=$DATA_PATH RESULTS_PATH=$RESULTS_PATH nextflow \
        -C $CONFIG_FILE -log $RESULTS_PATH/nextflow/nextflow.log \
        run $PIPELINE_PATH/pipeline/main.nf \
        --params_file $PARAMS_FILE $ARGS || STATUS=1
    python "$(dirname "$SCRIPT_PATH")/check_pipeline_results.py" \
        --results-path "$RESULTS_PATH" --data-path "$DATA_PATH" ${CHECKS[$STRATEGY]} || STATUS=1
done
exit $STATUS
