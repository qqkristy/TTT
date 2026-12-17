# My Plant Buddy：Z-Image 提示詞與 LoRA 訓練素材整理

這份是照你設計的「My Plant Buddy」小草寫的：
- Z-Image 提示詞：成長七階段、四種花、植物狀態、表情、動畫姿勢、花園場景
- 整理 LoRA 訓練素材的方法，目的是把這個小草的樣子固定下來

> 上一層資料夾的 `references/` 和 `lora-dataset/` 是之前扁平版 Sprout、Mochi、小雲的素材，畫風和你的 Plant Buddy 不同。**不要混在同一個 LoRA 裡訓練。**

---

## 一、提示詞怎麼組合

每張圖都由四塊拼起來：

```
[風格塊] + [角色塊] + [階段或花或狀態塊] + [構圖塊]
```

- **風格塊**和**角色塊**每次都一樣，角色才不會走樣。
- 中間那塊依你要的圖替換。
- 提示詞用英文寫，英文對顏色、材質和構圖的控制通常比較穩。

### 1. 風格塊（每張都加，不要改）

```
soft 3D render of a cute kawaii mascot, smooth soft matte surface with a gentle
subsurface glow, rounded chubby shapes, pastel colors, soft diffused lighting,
warm golden morning light, shallow depth of field, creamy blurred background,
clean edges, high detail, children's picture-book charm, calm and cozy mood
```

說明：
- 你的設計是柔光、霧面、圓潤的 3D 質感。之前你不喜歡黏土感，所以這裡刻意**不寫 clay**。
- 如果生成出來還是像黏土（有指紋或凹凸），在風格塊後面加 `perfectly smooth surface, no fingerprints, no texture bumps`。

### 2. 角色塊：hgbuddy

`hgbuddy` 是之後訓練 LoRA 用的觸發詞。訓練前它沒有意義，但先放著不會有影響，之後也不用改提示詞。

```
hgbuddy, a small round chubby plant spirit shaped like a soft bun, no neck,
body is creamy butter yellow fading into soft lime green at the top of the head,
tiny glossy dark brown bead eyes with a small white highlight,
soft pink blush on both cheeks, small gentle smile,
a short green stem growing from the top of the head with broad round
glossy yellow-green leaves
```

身體顏色可以參考（提示詞裡也可以直接寫色碼）：

| 部位 | 顏色 | 參考色碼 |
| --- | --- | --- |
| 身體 | 奶油黃 | `#F4E4B4` |
| 頭頂 | 淡萊姆綠 | `#C9DE8A` |
| 葉子 | 黃綠 | `#8DC63F` |
| 腮紅 | 粉紅 | `#F5A9A0` |
| 花盆 | 陶土米色 | `#E4C7A6` |

### 3. 花盆塊（第 7 階段和主視覺才加）

```
sitting in a round speckled terracotta pot in sandy beige, two tiny stubby
rounded arms resting on the rim of the pot
```

### 4. 構圖塊

| 用途 | 構圖塊 |
| --- | --- |
| 單張角色圖（App 用、訓練用） | `single character, centered, full body, front view, plain soft cream background (#FBF3EA), generous empty space around` |
| 側面 3/4 視角 | `single character, centered, full body, three-quarter view facing left, plain soft cream background` |
| 場景圖 | `in a sunny little greenhouse garden, soft bokeh of plants and flowers behind` |
| 要去背的素材 | `single character, centered, full body, plain flat light grey background (#EDEDED), no shadow on the background` |

---

## 二、成長七階段

> 你的設計圖上第 2 階段被寫成「3 Sprout」，這裡改成 2。

| 階段 | 中文 | 階段塊 |
| --- | --- | --- |
| 1 Seed | 種子 | `growth stage 1: a tiny oval seed version of the character, no stem and no leaves, eyes peacefully closed, half tucked into a small mound of soft brown soil, sleeping and calm` |
| 2 Sprout | 發芽 | `growth stage 2: small body, one thin short stem with two tiny round leaves on top, sitting on a small mound of soft brown soil, happy closed eyes` |
| 3 Baby Plant | 小苗 | `growth stage 3: slightly bigger body, a short stem with four small round leaves on top, sitting on a mound of soft brown soil, curious open eyes` |
| 4 Young Plant | 成長中 | `growth stage 4: bigger body, a sturdy stem with five or six broad round leaves fanning out on top, sitting on a mound of soft brown soil, cheerful smile` |
| 5 Budding | 含苞 | `growth stage 5: full size body, broad leaves, one closed pink tulip-like flower bud rising from the center of the leaves, excited smile` |
| 6 Blooming | 開花 | `growth stage 6: full size body, broad leaves, one fully open soft pink five-petal flower on top, tiny golden sparkles around, joyful closed-eye smile` |
| 7 Mature | 成熟 | `growth stage 7: full size body sitting in the pot, large lush leaves, a crown of soft pink and peach flowers on top, proud gentle smile` + 花盆塊 |

**一次出整排成長圖**（排版參考用，不要拿去訓練）：

```
[風格塊]
growth chart of the same character in seven stages from left to right on one
plain soft cream background, identical face, colors and proportions in every
stage, each stage slightly bigger than the last: seed in soil, sprout with two
leaves, baby plant with four leaves, young plant with six leaves, closed pink
bud, open pink flower with sparkles, mature plant in a terracotta pot with a
crown of pink and peach flowers, no text, no labels, no arrows
[角色塊]
```

---

## 三、四種花

都在第 6 階段，把階段塊換成下面的花塊。

| 花 | 對應的照護 | 花塊 |
| --- | --- | --- |
| Gentle Bloom 溫柔花 | 休息、正念 | `a fully open soft pink cosmos-like five-petal flower with a pale yellow center on top of the head, soft and gentle` |
| Sun Bloom 太陽花 | 運動、戶外 | `a bright sunflower with golden yellow petals and a brown center on top of the head, warm sunny glow` |
| Dream Bloom 夢之花 | 睡得好 | `several soft lavender sprigs in purple on top of the head, dreamy calm mood, faint twinkling stars` |
| Vital Bloom 活力花 | 均衡照顧 | `a vivid coral-orange hibiscus flower with a yellow stamen on top of the head, lively and bright` |

範例（Dream Bloom）：

```
[風格塊] [角色塊] full size body with broad leaves, several soft lavender sprigs
in purple on top of the head, dreamy calm mood, faint twinkling stars, peaceful
closed-eye smile. single character, centered, full body, front view, plain soft
cream background (#FBF3EA), generous empty space around
```

---

## 四、植物狀態

| 狀態 | 中文 | 狀態塊 |
| --- | --- | --- |
| Healthy | 元氣滿滿 | `leaves lifted up high, bright happy closed-eye smile, tiny golden sparkles around` |
| A Little Tired | 有點累 | `leaves drooping slightly, eyes softly closed, small sleepy mouth, a small floating "z z" above the leaves` |
| Resting（取代 Neglected） | 在等你 | `leaves folded down softly like a little blanket, calm sleepy face, peaceful, warm light, everything still green and healthy` |
| Recovering | 恢復中 | `small blue water droplets falling above, fresh new leaves, relieved gentle smile, a soft glow` |

**關於 Neglected（缺水）：** 你原本的設計有一片枯黃的葉子，表示「被忽略了」。這和你文件裡「不用罪惡感綁住使用者」的原則衝突，所以我寫的是「Resting 在等你」：植物還是綠的、健康的，只是在安靜休息。如果你想保留原本的設計，可以改用：

```
leaves drooping, one leaf tip turning light brown, a little thirsty face
```

建議只在使用者**自己回報**累或不舒服時才出現這個狀態，而不是因為使用者沒打開 App。

---

## 五、App 用的五個表情

這是之前「今天」畫面用到的五個表情，換成你的角色版本：

| 表情 | 什麼時候出現 | 表情塊 |
| --- | --- | --- |
| 平靜 calm | 平常 | `calm gentle smile, eyes open` |
| 開心 happy | 完成照護行動 | `eyes closed as happy upward arcs, open smiling mouth, tiny sparkles` |
| 想睡 sleepy | 睡不好的早晨 | `eyes closed, small yawning mouth, leaves drooping a little, floating "z z"` |
| 加油 cheer | 回診前一天 | `sparkling eyes, big smile, one tiny arm raised in a cheer, small sparkles` |
| 關心 caring | 身體不舒服時 | `softly worried eyebrows, small kind smile, hugging a small pink heart` |

**一次出四個表情**（同一張圖裡角色最一致，可以裁成四張拿去訓練）：

```
[風格塊]
character expression sheet, the same character shown four times in a 2x2 grid,
identical proportions, colors and leaves in every panel, each panel on the same
plain soft cream background, no text, no labels:
top left happy (eyes closed as upward arcs, open smile, sparkles),
top right sleepy (eyes closed, small yawn, floating "z z"),
bottom left cheering (sparkling eyes, big smile, one tiny arm raised),
bottom right caring (worried soft eyebrows, small smile, hugging a pink heart).
[角色塊] growth stage 4: a sturdy stem with five or six broad round leaves
```

---

## 六、動畫姿勢（之後給 MiniMax H3 當起始畫面）

每個姿勢先用 Z-Image 做出一張靜態圖，再交給影片模型做動作。

| 動畫 | 姿勢塊 |
| --- | --- |
| Idle 呼吸 | `calm resting pose, gentle smile, leaves relaxed` |
| Happy 開心 | `bouncing up a little, eyes closed in joy, tiny arms up, golden sparkles` |
| Watering 澆水 | `blue water droplets falling from above, eyes closed in relief, leaves spread open` |
| Growing 長大 | `a brand new small leaf unfolding on top, surprised happy face, soft glow` |
| Blooming 開花 | `a pink flower bursting open on top, golden star sparkles around, joyful` |
| Sleep 睡覺 | `fast asleep, eyes closed, leaves folded down, floating "z z", soft moonlight blue tint` |
| Recovering 恢復 | `water droplets above, leaves lifting back up, relieved smile` |

> 你的設計圖上還有 Droopy（垂頭喪氣），理由和上面 Neglected 一樣，建議只在使用者自己回報累的時候使用。

---

## 七、開花之後

| 畫面 | 提示詞重點 |
| --- | --- |
| My Garden 我的花園 | `a cozy sunny greenhouse with a wooden shelf, several versions of the same character in terracotta pots side by side, each with a different flower: pink cosmos, sunflower, lavender, white daisy, soft bokeh, warm light` |
| Collect Seeds 收集種子 | `three small glossy golden-brown oval seeds with tiny happy faces sitting together on a soft cream background, small sparkles` |
| Grow Another One 再種一株 | `a tiny sprout with two leaves in a small terracotta pot, fresh new beginning, soft morning light` |

---

## 八、Z-Image 設定建議

- **尺寸**：單張角色圖用 1024×1024，成長整排圖用 1536×640 左右的橫幅。
- **固定 seed**：同一張角色圖只換表情或狀態時，用同一個 seed，長相最穩定。
- **Turbo 版**：
  - Z-Image-Turbo 官方建議步數很少（大約 8–9 步），guidance 接近 0。
  - 在這種設定下，負面提示詞通常不起作用，所以「不要什麼」直接寫進提示詞（例如 `no text, no labels`）。
  - 實際數值以你 ComfyUI 裡那個版本的說明為準。
- **用你的原圖當參考，比只用文字準很多。** 單靠文字，模型只會畫出「類似的小草」，很難完全是你的小草。比較準的做法：
  - 如果你的 ComfyUI 有 Z-Image 的圖片編輯版（Edit），把你的原圖當參考圖，提示詞只寫要改的地方，例如「change the flower to a sunflower」。
  - 或用 img2img：把原圖放進去，denoise 設 0.4–0.6，再加上新的階段或表情塊。

---

## 九、整理 LoRA 訓練素材

目標：用 25–40 張圖，教模型記住「hgbuddy 就是這個小草」。

### 步驟 1：先準備「標準答案」

- 用你**原本的高解析度圖**，不要用設計總表裁下來的小圖。總表上每隻角色只有大約 130–200 像素，太小，訓練出來會糊。
- 如果手上只有總表，先用你的原工具，一次只產出一隻角色、1024×1024 以上，挑 5–8 張最滿意的當標準答案。

### 步驟 2：用參考圖產生變化

用上面第八節的 Edit 或 img2img 方法，以標準答案為基礎，產出各種變化。建議配置：

| 類別 | 張數 | 內容 |
| --- | --- | --- |
| 成長階段 | 10–12 | 7 個階段都要有，第 4–7 階段多做幾張（App 最常出現） |
| 四種花 | 6–8 | 每種花 1–2 張 |
| 表情與狀態 | 6–8 | 開心、想睡、加油、關心、恢復中等 |
| 角度 | 4–6 | 正面、左 3/4、右 3/4、側面；只有正面的話，LoRA 只會畫正面 |
| 背景 | 混著放 | 大約一半淡色素背景、一半溫室或花園場景，背景才不會被「學」進角色裡 |

### 步驟 3：挑圖檢查清單

每張都要通過：
- [ ] 臉和你的設計一樣：小小深色豆豆眼帶白色亮點、粉紅腮紅、小小的嘴
- [ ] 身體顏色對：奶油黃，頭頂漸層到淡綠
- [ ] 葉子形狀對：寬、圓、有光澤的黃綠葉
- [ ] 花盆一致：米色陶土、有小斑點
- [ ] 沒有多出來的手腳、眼睛或奇怪的融合
- [ ] 圖上**沒有文字、標籤、箭頭、浮水印**（總表裡的字要裁掉）
- [ ] 解析度至少 1024×1024，邊緣清楚
- [ ] 一張圖只有一隻角色（花園圖不要放進訓練集）

寧可少，也不要放走樣的圖。一張怪圖的影響比少五張好圖還大。

### 步驟 4：寫標註

每張圖配一個同名 `.txt` 標註檔，例如 `0007.png` 配 `0007.txt`。

原則：
- **固定不變的特徵不要寫**：身體顏色、眼睛、腮紅、葉子形狀、花盆樣式。這些讓 `hgbuddy` 這個觸發詞自己學會。
- **會變的東西要寫**：成長階段、花的種類、表情、姿勢、角度、背景。之後才能用提示詞控制它們。

範例：

```
hgbuddy, growth stage 6, sunflower on top of the head, joyful closed-eye smile, golden sparkles, front view, plain cream background
```

```
hgbuddy, growth stage 3, four small leaves, curious open eyes, sitting on a mound of soil, three-quarter view facing left, sunny greenhouse background
```

```
hgbuddy, growth stage 7, sitting in a pot, crown of pink and peach flowers, sleeping with eyes closed, floating z z, front view, plain cream background
```

### 步驟 5：資料夾結構

```
plant-buddy-dataset/
  images/
    0001.png
    0001.txt
    0002.png
    0002.txt
    ...
```

### 步驟 6：訓練設定（起始值）

| 設定 | 建議值 |
| --- | --- |
| rank | 16 |
| learning rate | 1e-4 |
| 步數 | 2000–3000 |
| 解析度 | 1024 |
| batch size | 1 |
| 存檔頻率 | 每 250 步存一次，方便挑最好的那一版 |

這些是常見的起始值，不是保證。實際上要看每一版的測試結果來挑。

### 步驟 7：測試 LoRA

每存一版，就用同一組 seed 跑下面這幾個測試提示詞，並排比較：

1. `hgbuddy, growth stage 2, two tiny leaves, happy, front view, plain cream background`
2. `hgbuddy, growth stage 6, lavender sprigs, sleeping, three-quarter view, plain cream background`
3. `hgbuddy, growth stage 7, sitting in a pot, sunflower, cheering with one arm raised, sunny garden background`
4. `hgbuddy, growth stage 4, hugging a small pink heart, worried soft eyebrows, side view`
5. `hgbuddy, growth stage 5, closed pink bud, wearing a tiny knitted scarf, snowy window background`（訓練集裡沒有的組合，測試會不會變通）

判斷：
- **太早**（還沒學會）：臉、顏色或葉子跟你的設計不像。
- **太晚**（學過頭）：每張都長一樣，階段、花或角度換不了，或背景都被拉成訓練圖的樣子。
- 挑兩者之間、第 5 個測試也畫得出來的那一版。

使用時在 ComfyUI 用 `LoraLoaderModelOnly` 載入，強度從 0.8 開始試，範圍大約 0.8–1.0。

---

## 注意事項

- **使用權**：如果你的 Plant Buddy 原圖是用其他 AI 生圖工具做的，請先確認那個工具的條款，允許拿產出來訓練模型和商用。
- **健康資料不要進這條流程**：這條流程只做角色素材，使用者的健康紀錄不要送進任何生圖或影片模型。
- **App 裡的互動動畫**：Z-Image 和 MiniMax H3 產出的是固定的圖和影片。會跟著點擊和資料切換的即時動畫（呼吸、點了會跳），還是建議用 Rive 製作。
