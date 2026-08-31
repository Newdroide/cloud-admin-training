FROM nginx

WORKDIR /usr/share/nginx/html

RUN rm -rf ./*

COPY ./html5up-editorial .

EXPOSE 80

CMD [ "nginx", "-g", "daemon off;" ]

