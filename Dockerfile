FROM ubuntu:22.04

RUN apt-get update -y \
    && apt-get install -y python3 python3-pip curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /src

COPY requirements.txt /src/requirements.txt
RUN python3 -m pip install --no-cache-dir -r requirements.txt

COPY . /src

ENV GREETING="Summer is here!"

EXPOSE 5001

CMD ["python3", "/src/application.py"]
