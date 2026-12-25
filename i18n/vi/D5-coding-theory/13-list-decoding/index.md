---
title: "Giải mã danh sách: thuật toán Sudan và thuật toán Guruswami-Sudan"
source: content/D5-coding-theory/13-list-decoding/index.md
source_hash: "3ed2db79"
translator: agent
reviewed_by: ""
---

Một từ của $\operatorname{RS}_{32}[32, 4]$ được gửi tới, và 20 trong 32 chữ cái của nó bị sai. Các bộ giải mã của Chương 8 dừng lại ở 14 lỗi. Bên nhận còn có thể biết được gì về thông điệp?

::: figure fig:ldec-opening {fig=d5-ldec-opening width=0.85}
Số lỗi mà thuật toán Guruswami-Sudan sửa được cho $\operatorname{RS}_{32}[32, 4]$, ứng với mỗi bội $r$. Đường nét đứt là bán kính giải mã duy nhất 14, và đường liền là $32 - \sqrt{96} \approx 22.2$.
:::

Bên nhận có thể yêu cầu một danh sách gồm mọi từ mã nằm trong một khoảng cách nào đó quanh từ nhận được. Ta chứng minh rằng danh sách này vẫn ngắn ở những khoảng cách vượt xa một nửa khoảng cách tối thiểu, và rằng một đa thức hai biến tìm ra được nó.

## Mục tiêu

Sau chương này, bạn có thể:

- chặn số từ mã trong một quả cầu Hamming, và từ đó chứng minh cận Elias-Bassalygo;
- nói được một bộ giải mã danh sách sửa được bao nhiêu lỗi ở một tốc độ cho trước, và vì sao không mã nào làm tốt hơn;
- tìm mọi từ mã của một mã Reed-Solomon ở gần một từ nhận được bằng phép nội suy hai biến;
- dùng các không điểm có bội cao để đạt tới bán kính $n - \sqrt{n(k - 1)}$, và chọn các tham số;
- tìm các nhân tử $y - f(x)$ của một đa thức hai biến.

## Kiến thức cần có

Từ tập này, bạn cần quả cầu Hamming (@def:chan-ball), hàm entropy (@def:chan-entropy), các cận tiệm cận (@thm:cbd-asymptotic), mã Reed-Solomon (@def:rsb-rs) và thuật toán Berlekamp-Welch (@alg:bwd-welch). Từ A1, bạn cần bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz) và định lý hạng và số khuyết (@thm:rank-nullity-maps). Từ A5, bạn cần phép chia cho một đa thức monic (@thm:pring-division). Bội của một nghiệm có trong S17 (@def:pgr-multiplicity).

Như trong Chương 8, đa thức 0 có bậc $-\infty$. Mã $\operatorname{RS}_q[n, k]$ có các điểm $\alpha_1, \dots, \alpha_n$, và các chữ cái của nó được đánh số từ 1 đến $n$.
