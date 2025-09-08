#!/bin/bash
# export MR_OUTPUT=/user/arkrasovski/movies/output #HDFS path
# hadoop fs -rm -r $MR_OUTPUT
# #find $HADOOP_HOME -name 'hadoop-streaming*.jar'
# hadoop jar /usr/local/hadoop/share/hadoop/tools/lib/hadoop-streaming-3.3.6.jar \
# -Dmapred.job.name='Simple streaming job reduce' \
# -Dmapred.reduce.tasks=1 \
# -files hdfs:///user/arkrasovski/scripts/mapper.py,hdfs:///user/arkrasovski/scripts/reducer.py \
# -mapper mapper.py \
# -reducer reducer.py \
# -input /user/arkrasovski/data \
# -output $MR_OUTPUT

#-Dmapred.reduce.tasks=1 - num of reducers
#-file and -mapper and -reducer are local!!!

# Пути в HDFS
INPUT_PATH=/user/arkrasovski/movies/data
OUTPUT_PATH=/user/arkrasovski/movies/output
DATE=$1
# MAPPER_HDFS=/user/arkrasovski/scripts/mapper.py
# REDUCER_HDFS=/user/arkrasovski/scripts/reducer.py

# Удаляем старый вывод (если есть)
hadoop fs -rm -r $OUTPUT_PATH
hadoop fs -rm -r $INPUT_PATH
hadoop fs -mkdir -p $INPUT_PATH
hadoop fs -put /home/arkrasovski/data/daily_data/ratings-${DATE}.csv  $INPUT_PATH
# Запуск Hadoop Streaming
hadoop jar /usr/local/hadoop/share/hadoop/tools/lib/hadoop-streaming-3.3.6.jar \
  -files ./scripts/mapreduce/mapper.py,./scripts/mapreduce/reducer.py \
  -mapper mapper.py \
  -reducer reducer.py \
  -mapper mapper.py \
  -reducer reducer.py \
  -input $INPUT_PATH \
  -output $OUTPUT_PATH \
  -jobconf mapred.job.name="Simple Streaming Job" \
  -jobconf mapred.reduce.tasks=1



  ###start-dfs.sh