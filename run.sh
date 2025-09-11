#!/bin/bash
export HADOOP_HOME=/usr/local/hadoop
export PATH=$HADOOP_HOME/bin:$PATH
export HADOOP_USER_NAME=hadoop
DATE=$1

# Пути в HDFS — используем папку пользователя
INPUT_PATH=/user/arkrasouski/movies/data
OUTPUT_PATH=/user/arkrasouski/movies/output

# Удаляем старый вывод (если есть)
hadoop fs -rm -r -f $OUTPUT_PATH
hadoop fs -rm -r -f $INPUT_PATH
# Создаём папку для входных данных

hadoop fs -mkdir -p $INPUT_PATH

# Загружаем файл
hadoop fs -put /home/arkrasouski/airflow-map-reduce/data/daily_data/ratings-${DATE}.csv $INPUT_PATH

# Запуск Hadoop Streaming
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-3.3.6.jar \
  -files /home/arkrasouski/airflow-map-reduce/scripts/mapreduce/mapper.py,/home/arkrasouski/airflow-map-reduce/scripts/mapreduce/reducer.py \
  -mapper mapper.py \
  -reducer reducer.py \
  -input $INPUT_PATH \
  -output $OUTPUT_PATH \
  -jobconf mapred.job.name="Simple Streaming Job" \
  -jobconf mapred.reduce.tasks=1 \
  -jobconf mapreduce.framework.name=local \
  -jobconf mapred.temp.dir=/user/arkrasouski/.staging
  ###start-dfs.sh