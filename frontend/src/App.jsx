import { useState } from "react";
import "./App.css";

function App() {
  const [activated, setActivated] = useState(false);
  const [access, setAccess] = useState("");
  const [unlocked, setUnlocked] = useState(false);

  const [texto, setTexto] = useState("");
  const [resultado, setResultado] = useState("");
  const [loading, setLoading] = useState(false);

  const [metodo, setMetodo] = useState("cesar");
  const [deslocamento, setDeslocamento] = useState(3);
  const [chave, setChave] = useState("");

  function handleUnlock() {
    if (access === "Cipher Master") {
      setUnlocked(true);
    }
  }

  async function handleEncrypt() {
    setLoading(true);
    setResultado("");

    let metodoPayload = { tipo: metodo };

    if (metodo === "cesar") {
      metodoPayload.deslocamento = Number(deslocamento);
    }

    if (metodo === "vigenere") {
      metodoPayload.chave = chave;
    }

    try {
      const response = await fetch("http://127.0.0.1:8000/encrypt", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          texto: texto,
          metodos: [metodoPayload]
        })
      });

      const data = await response.json();
      setResultado(data.resultado);
    } catch (error) {
      setResultado("Erro ao conectar com a API");
    }

    setLoading(false);
  }

  return (
    <div className="scene">

      {!activated && (
        <button
          className="sigil plate-button"
          onClick={() => setActivated(true)}
        >
          Ativar
        </button>
      )}

      <div className={`panel ${activated ? "active" : ""}`}>
        {!unlocked ? (
          <>
            <h2>Acesso Restrito</h2>

            <input
              type="text"
              placeholder="Palavra de acesso..."
              value={access}
              onChange={(e) => setAccess(e.target.value)}
            />

            <button onClick={handleUnlock}>
              Desbloquear
            </button>

            <div className="hint">
              Nem todo conhecimento deve ser revelado.
            </div>
          </>
        ) : (
          <>
            <h2>Crypto Lab</h2>

            <textarea
              placeholder="Digite o texto..."
              value={texto}
              onChange={(e) => setTexto(e.target.value)}
            />

            <select
              value={metodo}
              onChange={(e) => setMetodo(e.target.value)}
            >
              <option value="cesar">Cifra de César</option>
              <option value="atbash">Atbash</option>
              <option value="vigenere">Vigenère</option>
              <option value="tenis_polar">Tênis Polar</option>
            </select>

            {metodo === "cesar" && (
              <input
                type="number"
                placeholder="Deslocamento"
                value={deslocamento}
                onChange={(e) => setDeslocamento(e.target.value)}
              />
            )}

            {metodo === "vigenere" && (
              <input
                type="text"
                placeholder="Chave"
                value={chave}
                onChange={(e) => setChave(e.target.value)}
              />
            )}

            <button
              onClick={handleEncrypt}
              disabled={loading || !texto}
            >
              {loading ? "Criptografando..." : "Criptografar"}
            </button>

            <div className="result">
              {resultado}
            </div>
          </>
        )}
      </div>

    </div>
  );
}

export default App;