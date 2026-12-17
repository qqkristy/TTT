# Health Genie：角色定風格素材包

> **主角已改成你設計的 My Plant Buddy 小草。** 它的提示詞和 LoRA 素材整理方法在 [`plant-buddy/README.md`](plant-buddy/README.md)。這一頁下面是之前扁平版 Sprout、Mochi、小雲的素材，留作參考，不要和 Plant Buddy 混在同一個 LoRA 裡訓練。

這個資料夾是給 ComfyUI + Z-Image 用的起始素材，目標是把 Sprout 小芽、Mochi 麻糬、Gen 小雲的扁平風格固定下來，再訓練一個 LoRA，之後每張圖都保持同一個樣子。

> 這裡的圖都是照設計稿畫出來的向量圖，不是模型產出的圖。它們是「標準答案」，用來當參考圖和訓練起點。

## 資料夾內容

| 路徑 | 內容 |
| --- | --- |
| `references/png/` | 15 張乾淨的角色參考圖（3 個角色 × 5 個表情），1024×1024，燕麥色背景 |
| `references/svg/` | 同一批圖的向量檔，可以無損放大 |
| `lora-dataset/images/` | LoRA 起始訓練集：30 張 PNG，每張都有同名 `.txt` 標註檔 |
| `lora-dataset/svg/` | 訓練集的向量檔 |
| `tools/` | 產生這些圖的程式（改角色後重跑就能更新） |

五個表情：`calm` 平靜、`happy` 開心、`sleepy` 想睡、`cheer` 加油、`caring` 關心。

訓練集每個表情有兩種構圖：
- `_a`：角色較大，燕麥色背景
- `_b`：角色較小，背景是角色自己的淡色（小芽淡綠、麻糬淡桃、小雲淡紫）

## 標註裡的觸發詞

| 觸發詞 | 意思 |
| --- | --- |
| `hgflat style` | 整體扁平畫風 |
| `hg_sprout` | Sprout 小芽 |
| `hg_mochi` | Mochi 麻糬 |
| `hg_gen` | Gen 小雲 |

訓練好之後，生圖時寫上這些詞，就能叫出對應的畫風和角色。

## 步驟一：用參考圖產生新姿勢

只用這 30 張訓練，LoRA 只會畫正面坐著的樣子。所以要先用 Z-Image 做出一些新姿勢和新場景，挑好的加進訓練集。

1. 在 ComfyUI 的 **Templates（範本）** 裡打開官方的 Z-Image 範本，先確認能正常出圖。模型檔、文字編碼器、VAE 和步數設定都以官方範本為準。
2. 把範本改成圖生圖：
   - 加一個 **Load Image** 讀入 `references/png/` 的參考圖。
   - 接 **VAE Encode**，把結果接到 KSampler 的 `latent_image`。
   - KSampler 的 **denoise** 設在 **0.4–0.6**：越低越像原圖，越高變化越大。
3. 提示詞用「風格塊 + 角色塊 + 表情塊」（見下方），再加上想要的新動作，例如：
   - `waving one hand` 揮手
   - `side view, walking` 側面走路
   - `sitting on a round cushion` 坐在坐墊上
   - `holding a small calendar` 拿著小月曆
   - `wearing a tiny knitted scarf` 圍小圍巾
4. 如果你的 ComfyUI 有 Z-Image 的圖片編輯版（Edit），也可以直接用「參考圖 + 文字指令」改動作，通常更穩。
5. 同一個角色固定同一個 seed，比較容易保持一致。

## 步驟二：挑圖

每張候選圖都對一次這份清單，只要有一項不符合就不要用：

- [ ] 顏色和參考圖一樣（小芽鼠尾草綠、麻糬焦糖棕、小雲白色配杏色茶杯）
- [ ] 沒有漸層、沒有材質、身體沒有黑色外框
- [ ] 眼睛是小黑點（開心、想睡時是弧線），臉頰有桃色腮紅
- [ ] 比例對：小芽是蛋形、頭上兩片葉子；麻糬左膝有白色條紋繃帶
- [ ] 沒有多出來的手指、文字或奇怪的物件
- [ ] 背景乾淨、角色完整沒有被切掉

挑 **20–40 張**好的新圖，連同同名 `.txt` 標註檔（照現有標註的格式寫）一起放進 `lora-dataset/images/`。

## 步驟三：訓練 LoRA

- **工具**：可以用 [AI Toolkit（ostris）](https://github.com/ostris/ai-toolkit)。據我所知它有支援 Z-Image Turbo 的 LoRA 訓練，請以它的最新說明為準。
- **起始設定**（之後再依結果調整）：
  - rank：16（細節不夠再試 32）
  - learning rate：1e-4
  - 步數：2000–3000，每 250 步存一次
  - 解析度：1024（可以加 768 一起練）
  - batch size：1
- **訓練中的試畫提示詞**，每次存檔都看一下有沒有變好：
  - `hgflat style, hg_sprout, happy expression, waving`
  - `hgflat style, hg_mochi, sleepy expression, wrapped in a blanket`
  - `hgflat style, hg_gen, cheering expression, sparkles`
- **過度擬合的徵兆**：每張圖都長得跟訓練圖一模一樣、換不了動作。這時改用前面幾個存檔，或減少步數。

## 步驟四：在 ComfyUI 裡使用

在模型後面加 **LoraLoaderModelOnly**，強度先設 **0.8–1.0**，提示詞記得加觸發詞。

驗收方式：拿五個表情各生一張，和 `references/png/` 並排比對，看顏色、比例、表情是否一致。

## Z-Image 提示詞

**風格塊**（每張都加）：

```
flat vector illustration, cute app mascot, simple rounded geometric shapes,
solid flat colors, no gradients, no texture, no outlines on the body,
tiny solid black dot eyes, soft peach oval blush on both cheeks,
thin dark rounded line for the mouth, small flat oval shadow under the character,
calm pastel palette of sage green, caramel, apricot and cream,
plain warm oat background (#F6F3EC), character centered with generous empty space,
clean children's picture-book style, consistent proportions, high detail on clean edges
```

**角色塊**：

```
Sprout: a small round egg-shaped seed spirit, soft sage green body (#B9D6AE),
a short dark green stem on top (#3F6B4C) with two leaf shapes,
left leaf medium green (#7FAE7A), right leaf lighter green (#94C08C),
no arms, no legs, face in the lower middle of the body
```

```
Mochi: a chubby sitting otter, warm caramel brown fur (#B98A64),
cream belly and cream muzzle (#EAD3B8), small round darker ears (#9C7250),
small dark oval nose, a few thin whiskers, thick curved tail to the right,
holding a small apricot mug (#E8A87C) with two wisps of steam,
a little white bandage wrap with thin green stripes on its left knee
```

```
Gen: a soft puffy white cloud spirit with a face,
rising from a small apricot teacup (#E8A87C) on a short wisp of steam,
cloud body pure white with a very light blue-lavender tint,
a tiny four-point apricot sparkle star floating at the top right
```

**表情塊**：

| 表情 | 提示詞 |
| --- | --- |
| 平靜 | `calm gentle expression, open dot eyes, small soft curved smile` |
| 開心 | `very happy expression, eyes closed as upward curved arcs (^ ^), wide open smiling mouth with a small dark red inside, tiny apricot sparkles around` |
| 想睡 | `sleepy expression, eyes closed as downward curved lines, small round "o" mouth, two small lavender "z" letters floating at the top right, body slightly drooping` |
| 加油 | `cheering expression, big shiny black eyes with small white star highlights, big happy smile, small apricot and green sparkles around, slight bounce pose` |
| 關心 | `caring gentle expression, soft worried eyebrows raised in the middle, small soft smile, holding a small coral pink heart in front of the body` |

## 重新產生素材

改了角色或表情的畫法後，在 `tools/` 裡執行：

```
python3 build_dataset.py   # 產生 SVG 和標註
node render_png.js         # 把 SVG 轉成 PNG（需要 Playwright + Chromium）
```

## 注意事項

- **授權**：商用前請確認 Z-Image、MiniMax H3 和訓練工具的授權條款。
- **健康資料**：這條流程只用來做角色素材。使用者的健康資料不要放進任何生圖或訓練流程。
