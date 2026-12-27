const $ = id => document.getElementById(id);
const campos = ["id","nome","cpf","cep","logradouro","numero","complemento",
  "bairro","cidade","uf","telefone_fixo","celular","email"];

function mascarar(texto, padrao) {
  const digitos = texto.replace(/\D/g, "").split("");
  let saida = "";
  for (const c of padrao) {
    if (!digitos.length) break;
    saida += c === "#" ? digitos.shift() : c;
  }
  return saida;
}
document.querySelectorAll("[data-mascara]").forEach(campo => {
  campo.addEventListener("input", () => {
    let padrao = campo.dataset.mascara;
    if (campo.id === "celular" && campo.value.replace(/\D/g,"").length <= 10)
      padrao = "(##) ####-####";
    campo.value = mascarar(campo.value, padrao);
  });
});
$("uf").addEventListener("input", e => e.target.value = e.target.value.toUpperCase());

function limpar() {
  campos.forEach(c => $(c).value = "");
  document.querySelectorAll("#grade tbody tr").forEach(tr => tr.classList.remove("selecionado"));
  $("nome").focus();
}

async function carregarLista() {
  const clientes = await (await fetch("/api/clientes")).json();
  const corpo = document.querySelector("#grade tbody");
  corpo.innerHTML = "";
  for (const c of clientes) {
    const tr = document.createElement("tr");
    tr.innerHTML = `<td>${c.id}</td><td>${c.nome}</td>
      <td>${mascarar(c.cpf || "", "###.###.###-##")}</td>
      <td>${mascarar(c.celular || "", "(##) #####-####")}</td><td>${c.email}</td>`;
    tr.onclick = () => selecionar(c.id, tr);
    corpo.appendChild(tr);
  }
}

async function selecionar(id, tr) {
  const c = await (await fetch(`/api/clientes/${id}`)).json();
  campos.forEach(nome => {
    const campo = $(nome);
    campo.value = c[nome] ?? "";
    if (campo.dataset.mascara) campo.dispatchEvent(new Event("input"));
  });
  document.querySelectorAll("#grade tbody tr").forEach(x => x.classList.remove("selecionado"));
  tr.classList.add("selecionado");
}

$("form-cliente").addEventListener("submit", async evento => {
  evento.preventDefault();
  const dados = {};
  campos.forEach(c => dados[c] = $(c).value);
  const resposta = await fetch("/api/clientes", {
    method: "POST", headers: {"Content-Type": "application/json"},
    body: JSON.stringify(dados)});
  const resultado = await resposta.json();
  alert(resultado.mensagem || resultado.erro);
  if (resposta.ok) { limpar(); carregarLista(); }
});

$("btn-limpar").onclick = limpar;
$("btn-excluir").onclick = async () => {
  if (!$("id").value) return alert("Selecione um cliente na tabela!");
  if (!confirm("Deseja excluir este cliente?")) return;
  await fetch(`/api/clientes/${$("id").value}`, {method: "DELETE"});
  limpar(); carregarLista();
};
$("btn-cep").onclick = async () => {
  const cep = $("cep").value.replace(/\D/g, "");
  const dados = await (await fetch(`https://viacep.com.br/ws/${cep}/json/`)).json();
  if (dados.erro) return alert("CEP inválido ou não encontrado!");
  $("logradouro").value = dados.logradouro; $("bairro").value = dados.bairro;
  $("cidade").value = dados.localidade; $("uf").value = dados.uf;
};

carregarLista();
