---
title: "Lý thuyết kiểu Martin-Löf và kiểu đồng nhất"
source: content/F11-homotopy-type-theory/01-martin-lof-type-theory/index.md
source_hash: "7d0c5d04"
translator: agent
reviewed_by: ""
---

Chương này cố định lý thuyết kiểu của cuốn sách. Đó là lý thuyết của cuốn sách năm 2013 [@hottbook2013], thêm các số nguyên làm một kiểu cơ sở. Các bộ phận của nó là các hàm phụ thuộc và các cặp phụ thuộc, các kiểu hữu hạn, các số tự nhiên và các số nguyên, một tháp vũ trụ, và các kiểu đồng nhất. Phần lớn các quy tắc là quy tắc của F7 viết bằng ký hiệu mới. Những điểm mới là các quy tắc tính được phát biểu như phán đoán, quy nạp đường với một đầu mút cố định, và một cách đọc lôgic trong đó một chứng minh sự tồn tại cho ta một ví dụ. @fig:mltt-swap nêu câu hỏi mở đầu chương: một kiểu bằng chính nó theo bao nhiêu cách?

::: figure fig:mltt-swap {fig=f11-mltt-swap width=0.8}
Hai cách ghép kiểu $\mathbf{2}$ với chính nó. Bên trái, mỗi phần tử đi tới chính nó. Bên phải, phép đổi chỗ đưa $0_{\mathbf{2}}$ tới $1_{\mathbf{2}}$ và đưa $1_{\mathbf{2}}$ tới $0_{\mathbf{2}}$. Chương 4 chỉ ra rằng kiểu $\mathbf{2} = \mathbf{2}$ có một phần tử ứng với mỗi cách ghép.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- đọc và viết bốn loại phán đoán, và phân biệt một đẳng thức phán đoán $a \equiv b$ với một phần tử của kiểu $a = b$;
- dựng các hạng thức của các kiểu Π, các kiểu Σ, các kiểu tổng, các kiểu hữu hạn, $\mathbb{N}$ và $\mathbb{Z}$, và tính từng bước với các hàm khử của chúng;
- chứng minh các phát biểu bằng quy nạp trên $\mathbb{N}$, trên $\mathbb{Z}$ và trên các kiểu hữu hạn, và chứng minh rằng một hàm được định nghĩa bằng đệ quy là duy nhất, sai khác các đường;
- dùng quy nạp đường ở cả hai dạng, suy ra dạng có gốc từ J, và dùng kiểu của động cơ để giải thích vì sao J không chứng minh được rằng mỗi vòng là $\mathrm{refl}$;
- nêu những gì cuốn sách giả thiết, gồm các quy tắc, một tiên đề duy nhất và ba lược đồ quy tắc, và những gì nó không bao giờ giả thiết;
- đọc lôgic trong các kiểu, và chứng minh phép chọn trong lý thuyết kiểu và $\neg\neg(A + \neg A)$ mà không dùng tiên đề nào.

## Kiến thức cần có

Bạn cần F7, các Chương 7 đến 11: các [[pi-type|kiểu Π]] và các [[sigma-type|kiểu Σ]] (@def:dept-pi, @def:dept-sigma), phép chuyển đổi (@def:dept-conversion), các [[inductive-type|kiểu quy nạp]] cùng các [[recursor|hàm đệ quy nguyên thủy]] của chúng (@def:indt-recursor), các [[cumulative-universe|vũ trụ tích lũy]] (@def:univ-cumulative), và [[identity-type|kiểu đồng nhất]] cùng hàm khử J của nó (@def:idty-identity, @def:idty-j). Với bài tập bằng Lean, bạn cần các hạng thức và các kiểu trong Lean từ F4, Chương 2, chẳng hạn [[dependent-function-type|kiểu hàm phụ thuộc]] (@def:typ-dependent-function-type). F7 viết $\mathrm{Id}_A(a, b)$ và $\mathrm{Type}$; cuốn sách này viết $a =_A b$ và $\mathcal{U}$ cho cùng những thứ đó.
