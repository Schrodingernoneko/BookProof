from functools import lru_cache
from tkinter import ttk
LANGS=('简体中文','繁體中文','日本語','English')
index=0
def setlang(i):
    global index
    index=i
@lru_cache(maxsize=2)
def converter(mode):
    from opencc import OpenCC
    return OpenCC(mode)
def convert(text,target):
    if not text or target not in LANGS[:2] and target!='繁体中文':return text
    return converter('t2s' if target=='简体中文' else 's2t').convert(text)
labels={}
for line in """书籍 PDF|書籍 PDF|書籍 PDF|Book PDF
选择 PDF|選擇 PDF|PDF を選択|Choose PDF
原文|原文|原文|Source
横版简中|橫版簡中|簡体字・横書き|Simplified Chinese · horizontal
竖版繁中|直排繁中|繁体字・縦書き出力|Vertical Traditional
反向转换|反向轉換|逆変換|Reverse conversion
术语|術語|用語|Glossary
保护词|保護詞|保護語|Protected words
术语示例：支那=中国|術語範例：支那=中国|用語例：支那=中国|Term: 支那=中国
保护词示例：季候|保護詞範例：季候|保護語の例：季候|Protected: 季候
导入 CSV|匯入 CSV|CSV 読込|Import CSV
导出 CSV|匯出 CSV|CSV 出力|Export CSV
仅译文打印版 PDF|僅譯文列印版 PDF|訳文のみ PDF|Print PDF · text only
打开打印版？请在阅读器中按 Ctrl+P|開啟列印版？請在閱讀器按 Ctrl+P|PDF を開きますか？印刷は Ctrl+P|Open the PDF? Press Ctrl+P in the viewer.
竖排繁中|直排繁中|繁体字・縦書き|Traditional Chinese · vertical
竖排日文|直排日文|日本語・縦書き|Japanese · vertical
横排繁中|橫排繁中|繁体字・横書き|Traditional Chinese · horizontal
横排日文（从左到右）|橫排日文（由左至右）|日本語・横書き（左から右）|Japanese · left to right
横排日文（从右到左）|橫排日文（由右至左）|日本語・横書き（右から左）|Japanese · right to left
AI参考译文|AI參考譯文|AI参考訳|AI reference translation
简体中文|簡體中文|簡体字中国語|Simplified Chinese
繁体中文|繁體中文|繁体字中国語|Traditional Chinese
日文|日文|日本語|Japanese
英文|英文|英語|English
强制重校|強制重校|再校正|Recheck
从|從|開始|From
至|至|終了|To
全书范围|全書範圍|全ページ|Whole book
启用本地 AI|啟用本機 AI|ローカル AI を使用|Use local AI
本地模型|本機模型|モデル|Model
端口|連接埠|ポート|Port
连接模型|連接模型|接続|Connect
测试推理|測試推理|推論テスト|Test
预读|預讀|事前読解|Pre-read
近代白话|近代白話|近代中国語調|Early modern Chinese
提示词 / 术语 / 模型设置|提示詞 / 術語 / 模型設定|指示・用語・モデル設定|Prompts / Terms / Model
每行一项；示例不会自动保存。|每行一項；範例不會自動儲存。|1行1件。例は保存されません。|One per line. Examples are not saved.
截图快捷键|截圖快速鍵|画面OCRキー|Shortcut
录入|錄入|記録|Record
请按键|請按鍵|キー入力|Press key
默认|預設|既定|Default
快捷键格式无效|快速鍵格式無效|無効なキーです|Invalid shortcut
快捷键示例|快速鍵範例|入力例|Examples
开始推理 / 续跑|開始推理 / 繼續|開始 / 再開|Start / Resume
安全暂停|安全暫停|一時停止|Pause
导出对照全文PDF|匯出對照全文PDF|全文対照PDFを書き出す|Export full parallel PDF
上一页|上一頁|前へ|Previous
下一页|下一頁|次へ|Next
纯文本|純文字|テキスト|Text
导出选页|匯出選頁|選択範囲を出力|Export range
自动校订|自動校訂|自動校正|Auto-apply
原书影像|原書影像|原本画像|Scan
译文 / 重排稿|譯文 / 重排稿|訳文 / 再組版|Translation / Reflow
校订 F2|校訂 F2|校正 F2|Proofread F2
中文编辑 F2|編輯 F2|編集 F2|Edit F2
填入建议|填入建議|提案を反映|Apply
保存本列|儲存本列|行を保存|Save line
恢复原文|恢復原文|原文に戻す|Restore
重新自动|重新自動|自動に戻す|Reset auto
翻译|翻譯|翻訳|Translate
日文 OCR 校对|日文 OCR 校對|日本語 OCR 校正|Japanese OCR
繁体 OCR 校对|繁體 OCR 校對|繁体字 OCR 校正|Chinese OCR
术语 / 保护词|術語 / 保護詞|用語 / 保護語|Terms / Protected
原生中文编辑|原生編輯|標準エディタ|Native editor
保存本书设置|儲存本書設定|設定を保存|Save settings
全书|全書|全体|Book
中文编辑|編輯|編集|Edit
中文校订 · Windows 原生输入框|校訂 · Windows 編輯器|校正 · Windows|Edit · Windows
取消|取消|キャンセル|Cancel
界面语言|介面語言|表示言語|Interface language
全书预读|全書預讀|全体の事前読解|Pre-read book
使用全书背景|使用全書背景|全体の背景を使用|Use book context
全书均匀采样，最多12页|全書均勻取樣，最多12頁|全体から最大12ページを抽出|Sample up to 12 pages across the book
保存全书摘要|儲存全書摘要|要約を保存|Save summary
生成全书摘要|產生全書摘要|要約を生成|Generate summary
正在识别原文|正在辨識原文|原文認識中|Reading source
原文预览，等待翻译|原文預覽，等待翻譯|原文プレビュー・翻訳待ち|Source preview · translation pending
未识别到文字|未辨識到文字|文字なし|No text detected
请等待译文完成|請等待譯文完成|翻訳を完了してください|Finish translation first
疑似日文，仍按繁中处理？|疑似日文，仍按繁中處理？|日本語の可能性があります。繁体字として続行しますか？|Japanese detected. Continue as Traditional Chinese?
局部影像复核|局部影像複核|画像で確認|Visual check
视觉不可用|影像不可用|画像確認不可|Vision unavailable
记录模型答复|記錄模型答覆|回答を保存|Log replies
切换预算时暂停|切換預算時暫停|予算変更時に停止|Pause for budget changes
思考目标|思考目標|推論目標|Thinking target
预算由 LM Studio 控制；记录答复会在本机保存书籍片段。|預算由 LM Studio 控制；記錄答覆會在本機儲存書籍片段。|予算は LM Studio で設定。回答ログには本文を含みます。|LM Studio controls budgets. Saved replies may contain book text.
请在 LM Studio 设置校对思考预算|請在 LM Studio 設定校對思考預算|LM Studio で校正の予算を設定：|Set LM Studio proofing budget to:
请在 LM Studio 设置翻译思考预算|請在 LM Studio 設定翻譯思考預算|LM Studio で翻訳の予算を設定：|Set LM Studio translation budget to:
需复核|需複核|要確認|Review
原文预览，处理中|原文預覽，處理中|原文プレビュー・処理中|Source preview · processing
AI 校订|AI 校訂|AI 校正|AI edits
手动修改|手動修改|手動編集|Manual edits
提示词风格|提示詞風格|翻訳スタイル|Style
常规|一般|標準|Standard
截图设置|截圖設定|画面OCR設定|Snip settings
开始框选|開始框選|範囲を選択|Select area
自动翻译|自動翻譯|自動翻訳|Auto translate
自动复制|自動複製|自動コピー|Auto copy
仅 OCR|僅 OCR|OCR のみ|OCR only
测试连接|測試連線|接続テスト|Check server
保存设置|儲存設定|設定を保存|Save settings
截图识别|截圖辨識|画面OCR|Snip OCR
现代日漫|現代日漫|現代漫画|Modern manga
漫画版式|漫畫版式|漫画レイアウト|Manga layout
自动单双页|自動單雙頁|自動判定|Auto
单页|單頁|単ページ|Single
双页·右先|雙頁·右先|見開き・右から|Spread · RTL
快捷键被占用|快速鍵已佔用|使用中|Hotkey in use
已复制|已複製|コピー済み|Copied
复制|複製|コピー|Copy
重新识别|重新辨識|再認識|Retry OCR
就绪|就緒|準備完了|Ready
选择 PDF 后点开始|選擇 PDF 後開始|PDF を選んで開始|Choose a PDF to begin
本地模型可选|本機模型可選|ローカルモデルは任意です|Local model optional
未校对|未校對|未校正|Not proofread
校对建议|校對建議|校正候補|Proofreading suggestions
校对原文|校對原文|原文校正|Proofreading
校对失败，已停止|校對失敗，已停止|校正失敗・停止|Proofreading failed; stopped
已停止|已停止|停止|Stopped
已暂停|已暫停|一時停止|Paused
处理完毕|處理完畢|完了|Complete
仅用于本书|僅用於本書|書籍設定|Book settings
每行一个保护词；原词=译名 同时指定翻译译法。校对不会改动左侧词。|每行一個保護詞；原詞=譯名。|1行に1語。原語=訳語。原語は保護されます。|One protected term per line. Use source=translation.
只写任务要求。输出格式、编号及术语由程序自动附加。|只寫任務要求，格式與術語自動加入。|指示のみ入力。形式と用語は自動追加。|Enter instructions only. Format and terms are added automatically.
推理预算跟随 LM Studio；预读可调高预算，正文可切回原设置。|推理預算由 LM Studio 設定。|推論量は LM Studio で設定します。|Configure the reasoning budget in LM Studio.
F2 编辑 · 记得保存本列|F2 編輯 · 請儲存本列|F2 編集・行を保存してください|F2 to edit · Save the line
已应用|已套用|適用済み|Applied
已手动指定|已手動指定|手動|Manual
待核对|待核對|要確認|Review
模型建议|模型建議|AI 提案|AI suggestion
全页|全頁|全ページ表示|Full page""".splitlines():
    cols=line.split('|')
    labels[cols[0]]=cols
labels.update({
'启用 AI':['启用 AI','啟用 AI','AI 有効','Enable AI'],
'手动参考':['手动参考','手動參考','手動設定の目安','Manual reference'],
'预算仅作提醒，由服务端控制；日志可能含书籍原文。':['预算仅作提醒，由服务端控制；日志可能含书籍原文。','預算由服務端控制；記錄可能含原文。','予算はサーバー側で設定。ログは本文を含む場合があります。','Server controls reasoning. Logs may include book text.'],
'云端仅限书籍文字，可能收费。密钥仅本次有效。':['云端仅限书籍文字，可能收费。密钥仅本次有效。','雲端僅限書籍文字，可能收費。金鑰僅本次有效。','書籍テキストのみ送信。課金の可能性あり。キーは今回のみ。','Book text only. Charges may apply. Key stored in memory only.']
})
labels['AI 建议']=['AI 建议','AI 建議','AI 提案','AI suggestions']
labels['全部建议']=['全部建议','全部建議','提案一覧','All suggestions']
def tr(text):
    key=text.strip()
    if key in labels:return text.replace(key,labels[key][index])
    for prefix in ('章节 ','预读 · ','仅用于本书 · '):
        if text.startswith(prefix):return tr(prefix.split()[0])+text[len(prefix.split()[0]):]
    return text
def localize(w):
    if isinstance(w,ttk.Notebook):
        if not hasattr(w,'original_tabs'):w.original_tabs=[w.tab(i,'text') for i in w.tabs()]
        for i,t in enumerate(w.original_tabs):w.tab(i,text=tr(t))
    if w.winfo_class()=='Toplevel':w.title(tr(w.title()))
    if w.winfo_class() in ('Button','TButton','TCheckbutton','TLabel','Label') and not w.cget('textvariable'):
        if not hasattr(w,'original_label'):w.original_label=w.cget('text')
        w.configure(text=tr(w.original_label))
    for child in w.winfo_children():localize(child)

