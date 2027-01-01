FROM node:slim AS node_deps_installer

WORKDIR /app/

COPY ./package*.json .
RUN npm ci


FROM python:slim

WORKDIR /app/

COPY --from=node_deps_installer /app/node_modules/ /app/node_modules/

COPY ./requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app/

CMD ["python", "src/main.py"]

