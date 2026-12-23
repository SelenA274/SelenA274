<img alt="Selen, Software Engineering Student" src="./assets/banner.svg" width="100%">

I'm Selen Amasha, a software engineering student at **Kinneret Academic College**. I build full-stack web apps with **Next.js, TypeScript and Node.js**, and mobile apps with **Flutter and Firebase**. I designed and built VELO Beauty, a complete e-commerce platform, on my own. In team projects I usually own the frontend and UI.

I'm currently building **CarCare**, a car-management app in Flutter.

**Contact:** [LinkedIn](https://www.linkedin.com/in/selen-amasha-b88a23396/) · [selenamasha6@gmail.com](mailto:selenamasha6@gmail.com)

## VELO Beauty

A full-stack e-commerce platform for beauty products, built solo from database to UI. It is one system in three repositories: customers shop in the storefront, administrators run the shop from the CRM, and both use the same API.

<p>
<picture>
  <source media="(max-width: 600px)" srcset="./assets/architecture-mobile.svg">
  <img alt="Architecture: the Storefront and the CRM Dashboard call the Backend API over REST. The API pushes live stock updates to the Storefront over Socket.IO, stores data in MongoDB, keeps images in Cloudinary and sends login codes and order updates by email." src="./assets/architecture.svg" width="100%">
</picture>
</p>

| Component | What it does | Built with |
| :-- | :-- | :-- |
| **[Storefront](https://github.com/SelenA274/storefront)** | Product catalog with variants and reviews, cart, checkout, order history, and stock that updates live on the product page | Next.js, React, TypeScript, Redux Toolkit, Tailwind CSS |
| **[Backend API](https://github.com/SelenA274/ecommerce-backend)** | JWT authentication, admin-only routes, request validation, rate limiting, image uploads and real-time stock events | Node.js, Express, TypeScript, MongoDB, Socket.IO |
| **[CRM Dashboard](https://github.com/SelenA274/crm)** | Two-factor admin login, revenue charts, low-stock alerts, and management of products, orders and users | Next.js, React, TypeScript, Redux Toolkit, Recharts |

**How it works**

- **Placing an order:** the API checks and lowers the stock, then saves the order. It sends the new stock count to everyone viewing that product, so the page updates without a refresh. Payment is simulated.
- **Order emails:** the customer gets a confirmation email, and another one each time an administrator changes the order status.
- **Admin login:** after the password, the API emails a one-time code that expires in 10 minutes. Only a correct code gives access to the CRM.
- **Protection:** managing products, orders and users requires an admin role, which the API checks on every request. Input is validated with Joi, and requests are rate limited.

## CarCare

[CarCare](https://github.com/SelenA274/CarCare) is a mobile app that keeps everything about a car in one place, in Hebrew and English. It is a two-person college project built with Flutter, Firebase and Supabase, and still in development.

**My part**

- **Garage:** add, edit and archive vehicles with photos. The vehicle type decides whether the app offers refuelling, charging or both.
- **Maintenance log:** service history with photo or PDF attachments, and a suggestion for the next service.
- **Fuel and charging log:** consumption calculated from one full tank to the next, or in kWh per 100 km for electric cars.
- **Expenses:** a monthly summary that includes maintenance and fuel costs and counts each cost only once.

My teammate owns the service reminders, invoice scanning and AI assistant.

## Tech stack

**Languages**

<p>
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-111B33?style=flat-square&logo=typescript&logoColor=60A5FA">
  <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-111B33?style=flat-square&logo=javascript&logoColor=60A5FA">
  <img alt="Python" src="https://img.shields.io/badge/Python-111B33?style=flat-square&logo=python&logoColor=60A5FA">
  <img alt="Dart" src="https://img.shields.io/badge/Dart-111B33?style=flat-square&logo=dart&logoColor=60A5FA">
  <img alt="HTML5" src="https://img.shields.io/badge/HTML5-111B33?style=flat-square&logo=html5&logoColor=60A5FA">
  <img alt="CSS" src="https://img.shields.io/badge/CSS-111B33?style=flat-square&logo=css&logoColor=60A5FA">
</p>

**Frontend and mobile**

<p>
  <img alt="React" src="https://img.shields.io/badge/React-111B33?style=flat-square&logo=react&logoColor=60A5FA">
  <img alt="Next.js" src="https://img.shields.io/badge/Next.js-111B33?style=flat-square&logo=nextdotjs&logoColor=60A5FA">
  <img alt="Redux Toolkit" src="https://img.shields.io/badge/Redux_Toolkit-111B33?style=flat-square&logo=redux&logoColor=60A5FA">
  <img alt="Tailwind CSS" src="https://img.shields.io/badge/Tailwind_CSS-111B33?style=flat-square&logo=tailwindcss&logoColor=60A5FA">
  <img alt="Vite" src="https://img.shields.io/badge/Vite-111B33?style=flat-square&logo=vite&logoColor=60A5FA">
  <img alt="Flutter" src="https://img.shields.io/badge/Flutter-111B33?style=flat-square&logo=flutter&logoColor=60A5FA">
</p>

**Backend and data**

<p>
  <img alt="Node.js" src="https://img.shields.io/badge/Node.js-111B33?style=flat-square&logo=nodedotjs&logoColor=60A5FA">
  <img alt="Express" src="https://img.shields.io/badge/Express-111B33?style=flat-square&logo=express&logoColor=60A5FA">
  <img alt="Socket.IO" src="https://img.shields.io/badge/Socket.IO-111B33?style=flat-square&logo=socketdotio&logoColor=60A5FA">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-111B33?style=flat-square&logo=fastapi&logoColor=60A5FA">
  <img alt="MongoDB" src="https://img.shields.io/badge/MongoDB-111B33?style=flat-square&logo=mongodb&logoColor=60A5FA">
  <img alt="Mongoose" src="https://img.shields.io/badge/Mongoose-111B33?style=flat-square&logo=mongoose&logoColor=60A5FA">
  <img alt="SQLite" src="https://img.shields.io/badge/SQLite-111B33?style=flat-square&logo=sqlite&logoColor=60A5FA">
  <img alt="Firebase" src="https://img.shields.io/badge/Firebase-111B33?style=flat-square&logo=firebase&logoColor=60A5FA">
  <img alt="Supabase" src="https://img.shields.io/badge/Supabase-111B33?style=flat-square&logo=supabase&logoColor=60A5FA">
</p>

**Tools**

<p>
  <img alt="Git" src="https://img.shields.io/badge/Git-111B33?style=flat-square&logo=git&logoColor=60A5FA">
  <img alt="GitHub" src="https://img.shields.io/badge/GitHub-111B33?style=flat-square&logo=github&logoColor=60A5FA">
  <img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub_Actions-111B33?style=flat-square&logo=githubactions&logoColor=60A5FA">
  <img alt="Postman" src="https://img.shields.io/badge/Postman-111B33?style=flat-square&logo=postman&logoColor=60A5FA">
  <img alt="pytest" src="https://img.shields.io/badge/pytest-111B33?style=flat-square&logo=pytest&logoColor=60A5FA">
</p>

## More projects

| Project | About | Built with |
| :-- | :-- | :-- |
| **[Golan Experience](https://github.com/SelenA274/golan-experience)** | Visitors find a cherry farm in the Golan and book a picking slot, farmers manage capacity and approve bookings, and an admin approves farms. Works in Hebrew and Arabic. Course project in a team of three; I built the frontend and UI. | React, Vite, Express, SQLite, Leaflet |
| **[Student Migration](https://github.com/SelenA274/student-migration)** | A secured REST endpoint that adds new fields to existing student records in MongoDB. A dry run reports how many records would change, running it twice is safe, and it emails a report at the end. | Node.js, Express, Mongoose, Nodemailer |

Smaller ones: a [notes API](https://github.com/SelenA274/Notes_server) in FastAPI, a Python workshop project on [study-room booking](https://github.com/SelenA274/roombook-py) with pytest and CI, and a playful [Runaway Button](https://github.com/SelenA274/Runaway-Button).
