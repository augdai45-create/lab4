FROM ubuntu
RUN apt update -y
RUN apt install python3 -y
RUN mkdir /labexam
COPY housing.csv /labexam/
COPY housing.py /labexam/
WORKDIR /labexam
CMD [ "/usr/bin/python3","housing.py" ]
