FROM python:3.14-slim-trixie
WORKDIR /app
# The app uses only the standard library, so nothing is installed here.
# requirements.txt lists test tools, which do not belong in the image.
COPY app.py ./
COPY notifications ./notifications
RUN useradd --system --uid 10001 --no-create-home appuser
USER 10001
CMD ["python", "app.py"]
