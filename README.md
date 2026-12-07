# Lupa mágica

[Jogar online](https://lupa-magica-descobertas.lucas959446.chatgpt.site)

Jogo educativo em português para explorar água, madeira, plástico e alumínio. React, TypeScript, Three.js, React Three Fiber, Drei e Vite.

## Executar
```sh
npm ci
npm run dev
```
O servidor usa a porta 3000. `npm run build` verifica TypeScript e gera `dist/` para hospedagem estática.

## Verificar
Com o servidor em execução:
```sh
npx playwright install chromium
npm test
```
O teste percorre os quatro materiais, estados da água, montagem de H₂O, persistência das descobertas e layout móvel.

## Modelo educativo
As transições trocam representações em escalas diferentes. Cores, distâncias e movimentos não estão em escala real. Madeira: células e exemplo de celulose. Plástico: cadeias genéricas. Colher: alumínio. Nuvem eletrônica: representação qualitativa, sem órbitas. Os pontos da nuvem não contam elétrons individuais. A visualização do gelo é esquemática, não uma rede cristalina exata.

Narração opcional via Web Speech API, dependente das vozes do navegador. Progresso local, sem conta ou backend. Os quatro objetos usam modelos GLB autorais criados no Blender; moléculas e estruturas continuam procedurais. Fontes Google com fallback local. Requer WebGL. Validar o desempenho e a voz no tablet de destino.

## Objetos criados no Blender
Modelos criados com Blender 4.3.2. Instale o Blender para editar ou regenerar os modelos.
- Fontes editáveis e cenas de estúdio: `art/water.blend`, `art/wood.blend`, `art/plastic.blend`, `art/metal.blend`.
- Modelos usados pelo jogo: `public/models/*.glb` (aproximadamente 1,8 MB no total).
- Gerador reproduzível: `blender -b -t 6 --python art/create_models.py`.
- Revisão visual no navegador: `node art/check-models.mjs` (servidor na porta 3000).
- Materiais PBR, geometria arredondada, vidro com parede interna, madeira com veios, carrinho detalhado e colher côncava.
A iluminação de estúdio do Blender e a iluminação em tempo real do navegador são diferentes. Transparência simplificada para compatibilidade web. As imagens PNG de estúdio são prévias de revisão; a versão interativa usa diretamente os modelos GLB.

## Bilingual exploration / Exploração bilíngue
Use **Português / English** to switch all game text and narration requests. The selected language is saved locally. New observation tips, color keys, a pause button, a vapor prediction activity and a fifth particle level explain what each drawing represents. Proton and neutron views show their three valence quarks; electrons are presented as elementary particles.

`npm run test:content` verifies complete content in both languages. `TEST_BASE_URL=http://localhost:3000 npm test` runs the browser regression suite with the app running. See [RESEARCH.md](RESEARCH.md) for sources, scientific simplifications, limitations and future suggestions.

## Monster truck de referência
O brinquedo foi remodelado a partir de três fotos fornecidas pelo usuário: picape cinza com grafismos amarelos e pretos, vidros âmbar, caçamba aberta com gaiola amarela, chassi elevado e quatro pneus grandes com sulcos em V. A geometria e os grafismos são autorais; as fotos não são incluídas no repositório. Medidas e detalhes não visíveis são aproximados.

`art/monster_truck.py` define o novo modelo; `ONLY_MODEL=plastic blender -b -t 6 --python art/create_models.py` regenera `art/plastic.blend`, `public/models/plastic.glb` e a imagem de revisão. O nome técnico `plastic` foi mantido para compatibilidade com as atividades; a composição real das peças não foi inferida das fotos.

## Nosso corpo / Our body
Quinto exemplo: personagem infantil vestido, células animais esquemáticas, montagem de uma molécula de água, átomo de oxigênio-16 e partículas. Cabelo castanho e pose inspirados na referência; não é uma reconstrução anatômica ou biométrica. A foto original não é distribuída. O modelo está em `art/body.blend` e `public/models/body.glb`; `art/body_avatar.py` define sua geometria. Para regenerar: `ONLY_MODEL=body blender -b -t 6 --python art/create_models.py`.

As legendas distinguem membrana, interior e núcleo celular. As dicas diferenciam explicitamente núcleo celular de núcleo atômico e explicam que água é apenas uma das muitas substâncias presentes no corpo. Todo o conteúdo está em português e inglês. O contador de descobertas e a seleção móvel agora incluem cinco exemplos.
