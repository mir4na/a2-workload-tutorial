# Event-Driven dengan RabbitMQ

- Nama: Muhammad Afwan Hafizh
- NPM: 2306208855

_Dalam pengerjaan ini, saya menggunakan generative AI, yaitu codex, untuk membantu dalam pengerjaan soal ini._
![image6](image-5.png)
![image7](image-6.png)

## Requirements

- Docker + Docker Compose
- Python 3.10+

## Structure

- `docker-compose.yml`: menjalankan RabbitMQ.
- `producer.py`: mengirim event ke queue.
- `consumer.py`: menerima dan memproses event secara real-time.
- `requirements.txt`: dependensi Python.

## Run broker

```bash
docker compose up -d
```

RabbitMQ UI: http://localhost:15672 (user/pass: guest/guest)

## Run consumer

```bash
python consumer.py
```

## Run producer

```bash
python producer.py
```

Producer akan mengirim beberapa event dan menandai pesan sebagai durable.
Consumer akan menampilkan pesan yang diterima secara real-time.

Demonstrasi:

**Case 1**
Run consumer terlebih dahulu, kemudian run producer.

![image1](image.png)
![image2](image-1.png)

**Case 2**
Stop consumer, lalu run producer, kemudian run lagi consumer.

![image3](image-2.png)
![image4](image-3.png)
![image5](image-4.png)

Producer membuat koneksi ke RabbitMQ dan mengirim pesan ke queue ```events.task```. Lalu, queue dibuat *durable* sehingga event tetap tersimpan jika broker restart (selama persistence aktif) -> consumer melakukan *subscribe* ke queue, menerima pesan, memprosesnya, lalu mengirim *ack*.

### Asynchronous vs Request–Response

- **Asynchronous (event-driven)**: Producer membuat koneksi ke RabbitMQ dan mengirim pesan ke queue events.task. Queue dibuat durable sehingga event tetap tersimpan jika broker restart (selama persistence aktif). Consumer melakukan subscribe ke queue, menerima pesan, memprosesnya, lalu mengirim ack.

- **Request–Response**: Client menunggu respons dari server (sinkron). Jika server lambat/down, request akan gagal atau timeout. Ini cocok untuk kebutuhan respon langsung (misalnya query data).
