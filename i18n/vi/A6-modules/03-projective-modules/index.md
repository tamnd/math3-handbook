---
title: Môđun tự do và môđun xạ ảnh
source: content/A6-modules/03-projective-modules/index.md
source_hash: "f2cc349b"
translator: agent
reviewed_by: ""
---

Một ánh xạ đi ra từ một môđun tự do có thể gửi cơ sở đến bất cứ đâu. Vì vậy, nếu $p: M \to N$ là toàn ánh và $f: F \to N$ là một ánh xạ từ một môđun tự do, thì mỗi vectơ cơ sở của $F$ có một nghịch ảnh qua $p$, và khi chọn một nghịch ảnh cho mỗi vectơ cơ sở, ta được một ánh xạ $g: F \to M$ với $pg = f$. Một môđun có tính chất nâng này được gọi là xạ ảnh. Môđun tự do là xạ ảnh, và @fig:proj-opening cho thấy một môđun không xạ ảnh: ánh xạ đồng nhất của $\mathbb{Z}/2$ không nâng được qua $\mathbb{Z} \to \mathbb{Z}/2$.

::: figure fig:proj-opening {fig=a6-proj-opening width=0.95}
Trái: một môđun $P$ là xạ ảnh khi mọi ánh xạ $f: P \to N$ nâng được qua mọi toàn ánh $p: M \to N$, tức là có $g: P \to M$ với $pg = f$. Phải: $\mathbb{Z}/2$ không xạ ảnh trên $\mathbb{Z}$. Ánh xạ đồng nhất của $\mathbb{Z}/2$ không có ánh xạ nâng qua phép rút gọn $\mathbb{Z} \to \mathbb{Z}/2$, vì mọi đồng cấu $\mathbb{Z}/2 \to \mathbb{Z}$ đều bằng $0$.
:::

Môđun xạ ảnh chính là các hạng tử trực tiếp của môđun tự do. Trên một miền iđêan chính, các môđun xạ ảnh hữu hạn sinh đều tự do, nên A4 không cần đến chúng. Trên các vành khác, có nhiều môđun xạ ảnh hơn hẳn. Chương này tìm thấy chúng ở bốn nơi. Hai nơi đầu là một tích các vành như $\mathbb{Z}/6$ và vành ma trận $M_2(k)$. Nơi thứ ba là vành $\mathbb{Z}[\sqrt{-5}]$, ở đó một iđêan không phải iđêan chính lại là xạ ảnh. Nơi thứ tư là vành các hàm đa thức trên mặt cầu. Ở đó các trường vectơ tiếp xúc cho một môđun không tự do nhưng trở thành tự do sau khi cộng thêm một bản sao của vành. Các ma trận lũy đẳng mô tả được tất cả chúng. Mục cuối dùng môđun tự do để dựng giải thức cho một môđun, và đó là điểm khởi đầu của đại số đồng điều. Gói Go của chương kiểm tra các ma trận lũy đẳng trên $\mathbb{Z}$, $\mathbb{Q}$ và $\mathbb{Z}[\sqrt{-5}]$, và tính các giải thức tự do trên $\mathbb{Z}$ và $k[x]$.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một trình bày của một môđun, và nâng một ánh xạ đi ra từ một môđun tự do qua một toàn ánh;
- chứng minh rằng bốn dạng của định nghĩa môđun xạ ảnh là tương đương, và dùng dạng phù hợp với bài toán;
- đưa ra các môđun xạ ảnh không tự do trên $\mathbb{Z}/6$, trên $M_2(k)$ và trên $\mathbb{Z}[\sqrt{-5}]$, và chứng minh rằng trên một miền iđêan chính, các môđun xạ ảnh hữu hạn sinh đều tự do;
- mô tả một môđun xạ ảnh hữu hạn sinh bằng một ma trận lũy đẳng, và tính vết và hạng của nó;
- chứng minh rằng môđun các trường vectơ tiếp xúc trên mặt cầu là tự do ổn định, và giải thích vì sao nó không tự do;
- viết các giải thức tự do của $\mathbb{Z}/n$ trên $\mathbb{Z}$, của $k$ trên $k[x, y]$ và của $k$ trên $k[x]/(x^2)$.

## Kiến thức cần có

Từ A4, Chương 8, bạn cần [[free-module|môđun tự do]], tính chất phổ dụng của một cơ sở (@thm:modh-free-universal), [[short-exact-sequence|dãy khớp ngắn]] và bổ đề chẻ ra (@thm:modh-split). Từ A4, Chương 9, bạn cần các môđun con của môđun tự do trên một miền iđêan chính (@thm:snf-submodule-free) và dạng chuẩn Smith. Từ A4, các Chương 3, 4 và 7, bạn cần chuẩn của $\mathbb{Z}[\sqrt{-5}]$ (@def:idom-norm), iđêan $(2, 1 + \sqrt{-5})$ của @sec:ufd-failure, và [[ring-chinese-remainder|định lý phần dư Trung Hoa]]. Từ Chương 1, bạn cần các lũy đẳng và hạng tử trực tiếp (@thm:lmod-summands-idempotents) và số cơ sở bất biến, và từ Chương 2, bạn cần bổ đề chẻ ra trên một vành bất kỳ và [[chain-complex|phức xích]]. Từ A4, các Chương 5 và 11, bạn cần biết rằng $k[x, y]$ là một miền phân tích duy nhất (@thm:pring-ufd) và cần các vành Noether (@def:noeth-noetherian-ring), và từ A2, bạn cần lũy thừa ngoài (@thm:wedge-basis).
