#base image 

FROM python:3.14.4

# work dir
WORKDIR /app
#copy 
COPY . /app 
# run 
RUN pip install -r  requirements.txt
#port 
EXPOSE 5000

#command 
CMD [ "python" , "./app.py" ]