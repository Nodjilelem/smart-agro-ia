const express = require('express');
const cors = require('cors');
const axios = require('axios');

const app = express();
app.use(cors());
app.use(express.json());

// test
app.get('/', (req, res) => {
    res.send("SMART AGRO IA API fonctionne");
});

// envoyer image à l'IA
app.post('/predict', async (req, res) => {
    try {
        const response = await axios.post('http://localhost:5000/predict', req.body);
        res.json(response.data);
    } catch (error) {
        res.status(500).send("Erreur IA");
    }
});

app.listen(3000, () => console.log("Serveur démarré sur port 3000"));