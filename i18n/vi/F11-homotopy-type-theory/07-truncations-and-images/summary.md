---
title: "Tóm tắt"
source: content/F11-homotopy-type-theory/07-truncations-and-images/summary.md
source_hash: "7df5b845"
translator: agent
reviewed_by: ""
---

- Phép $n$-chặt cụt $\lVert A \rVert_n$ là một $n$-kiểu với một điểm $\lvert a \rvert_n$ cho mỗi $a : A$. Các lát cắt của một họ các $n$-kiểu trên nó là các lát cắt trên các điểm đó (@def:trnc-n, @prop:trnc-universal). Tại $n = -1$, nó là phép chặt cụt mệnh đề $\lVert A \rVert$ (@def:trnc-propositional).
- “Tồn tại thuần túy” và “hoặc theo nghĩa tồn tại thuần túy” là các phép chặt cụt của một Σ-kiểu và của một tổng (@def:trnc-logic). Dữ liệu duy nhất có thể ra khỏi một phép chặt cụt (@prop:trnc-unique-choice), nhưng tính đơn trị bác bỏ một phép chọn từ $\lVert A \rVert$ cho mọi kiểu (@prop:trnc-no-global-choice). Phép chọn cho các tập hợp là một giả thiết được nêu tên (@def:trnc-ac).
- Phép chặt cụt là một hàm tử, nó giao hoán với Σ ở dạng có phép chặt cụt bên trong, và hai phép chặt cụt liên tiếp rút về phép có bậc thấp hơn (@lem:trnc-functor, @prop:trnc-sigma, @lem:trnc-twice).
- Các đường của $\lVert A \rVert_{n+1}$ là các đường của $A$ sau phép $n$-chặt cụt (@thm:trnc-paths). Vậy $\Omega^k(\lVert A \rVert_{n+k}) \simeq \lVert \Omega^k(A) \rVert_n$, với tư cách các kiểu có điểm gốc và cùng với phép nối đường (@cor:trnc-loops).
- Một kiểu là $n$-liên thông nếu phép $n$-chặt cụt của nó co rút được, và một ánh xạ là $n$-liên thông nếu các thớ của nó là $n$-liên thông (@def:trnc-connected). Cách đánh số cho các ánh xạ lệch một đơn vị so với cách đánh số cổ điển.
- Một ánh xạ là $n$-liên thông khi và chỉ khi phép hợp thành với nó áp dụng trước là một tương đương trên các lát cắt của các họ $n$-kiểu (@thm:trnc-connected-induction). Một ánh xạ như thế là một tương đương trên các phép $n$-chặt cụt (@cor:trnc-connected-truncation). Một kiểu có điểm gốc là $n$-liên thông khi và chỉ khi điểm gốc của nó là một ánh xạ $(n-1)$-liên thông (@prop:trnc-point-connected).
- Mỗi ánh xạ được phân tích qua $n$-ảnh của nó thành một ánh xạ $n$-liên thông và một ánh xạ $n$-chặt cụt, và kiểu của các phân tích như thế co rút được (@def:trnc-image, @thm:trnc-image-factorization). Một phép nhúng đồng thời là toàn ánh thì là một tương đương (@cor:trnc-surjective-embedding).
- Thương tập hợp $A / R$ là phép $0$-chặt cụt của một bộ đối cân bằng (@def:trnc-quotient). Các ánh xạ từ nó vào các tập hợp là các ánh xạ tôn trọng $R$ (@prop:trnc-quotient-induction), và với một quan hệ tương đương, các đường của nó chính là $R$ (@thm:trnc-quotient-effective).
- Phép hợp thành với một ánh xạ $n$-liên thông áp dụng trước có các thớ chặt cụt trên các họ $k$-kiểu (@lem:trnc-precompose). Phép nối của một kiểu $n$-liên thông và một kiểu $m$-liên thông là $(n+m+2)$-liên thông (@thm:trnc-join-connectivity), và $S^n$ là $(n-1)$-liên thông (@cor:trnc-spheres).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lVert A \rVert$, $\lvert a \rvert$ | phép chặt cụt mệnh đề của $A$ và điểm của nó cho $a : A$ | @sec:trnc-propositional |
| $\exists_{x : A} P(x)$ | tồn tại thuần túy một $x : A$ với $P(x)$, tức là kiểu $\lVert \sum_{x : A} P(x) \rVert$ | @sec:trnc-propositional |
| $A \lor B$ | $A$ hoặc $B$, theo nghĩa tồn tại thuần túy, tức là kiểu $\lVert A + B \rVert$ | @sec:trnc-propositional |
| $\mathrm{AC}_{i, j}$ | tiên đề chọn cho các tập hợp của $\mathcal{U}_i$ và các họ tập hợp của $\mathcal{U}_j$ | @sec:trnc-propositional |
| $\lVert A \rVert_n$ | phép $n$-chặt cụt của $A$ | @sec:trnc-n |
| $\lvert a \rvert_n$ | điểm của $\lVert A \rVert_n$ cho $a : A$ | @sec:trnc-n |
| $\lVert f \rVert_n$ | ánh xạ $\lVert A \rVert_n \to \lVert B \rVert_n$ mà $f : A \to B$ cho | @sec:trnc-n |
| $\mathrm{isConn}_n(A)$ | mệnh đề nói rằng $A$ là $n$-liên thông, $\mathrm{isContr}(\lVert A \rVert_n)$ | @sec:trnc-connected |
| $\mathrm{im}_n(f)$ | $n$-ảnh của $f$, với các ánh xạ $h_f : A \to \mathrm{im}_n(f)$ và $g_f : \mathrm{im}_n(f) \to B$ | @sec:trnc-images |
| $\mathrm{im}(f)$ | ảnh của $f$, tức là $(-1)$-ảnh $\mathrm{im}_{-1}(f)$ | @sec:trnc-images |
| $\mathrm{Fact}_n(f)$ | kiểu của các phân tích của $f$ thành một ánh xạ $n$-liên thông và một ánh xạ $n$-chặt cụt | @sec:trnc-images |
| $A / R$, $[a]$ | thương tập hợp của $A$ theo $R$ và lớp của $a$ | @sec:trnc-quotients |
