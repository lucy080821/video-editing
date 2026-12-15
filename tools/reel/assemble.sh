#!/bin/bash
# usage: assemble.sh OUTDIR FINAL.mp4  (concat parts, mux mix.m4a, loudnorm -14 LUFS)
set -e; O=$1; F=$2
ls $O/part_*.mp4 | sed "s#^#file '$PWD/#;s#\$#'#" > $O/parts.txt
ffmpeg -v error -y -f concat -safe 0 -i $O/parts.txt -c copy $O/video_nosound.mp4
ffmpeg -v error -y -i $O/video_nosound.mp4 -i $O/mix.m4a -map 0:v -map 1:a -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $F
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of csv=p=0 $F
