---
title: "Tóm tắt"
source: content/G13-schemes/09-line-bundles-and-divisors/summary.md
source_hash: "f7ee670e"
translator: agent
reviewed_by: ""
---

- Một bó khả nghịch là một bó tự do địa phương hạng $1$. Các lớp tạo thành nhóm $\operatorname{Pic}(X)$, và các phần tử khả nghịch trên các phần giao của một phủ mô tả chúng (@prop:lbd-transition). Với một miền Dedekind $A$, ta có $\operatorname{Pic}(\operatorname{Spec} A) \cong \operatorname{Cl}(A)$ (@prop:lbd-dedekind).
- Một miền nguyên Noether đóng nguyên là giao của các địa phương hóa của nó tại các iđêan nguyên tố có độ cao $1$ (@thm:lbd-intersection). Vậy trên một lược đồ chuẩn tắc, chỉ đối chiều một là quan trọng với các cực điểm của một hàm.
- Một hàm hữu tỉ có một ước hữu hạn gồm các không điểm và các cực điểm. Nhóm lớp là $\operatorname{Div}(X)$ theo môđun các ước này. Nó là $0$ với một vành có sự phân tích duy nhất, và là $\mathbb{Z}$ với $\mathbb{P}^n_k$ (@thm:lbd-class-pn).
- Việc bỏ đi một tập con đóng cho một dãy khớp (@prop:lbd-open). Nếu tập mở có nhóm lớp $0$ thì các phần tử khả nghịch của nó cho tất cả các quan hệ (@prop:lbd-class-open).
- Trên một lược đồ nguyên, các ước Cartier theo môđun các ước chính là các phân thớ đường (@thm:lbd-cartier-pic). Các ước Cartier hữu hiệu là các lược đồ không điểm của các lát cắt chính quy (@prop:lbd-zeros).
- Trên một lược đồ Noether nguyên chuẩn tắc, $\operatorname{Pic}(X) \subseteq \operatorname{Cl}(X)$, và dấu bằng xảy ra khi và chỉ khi $X$ là phân tích duy nhất địa phương (@thm:lbd-factorial). Trên nón bậc hai, các nhóm này là $0$ và $\mathbb{Z}/2$ (@prop:lbd-cone).
- Một cấu xạ đến $\mathbb{P}^n_A$ là một bó khả nghịch cùng với $n + 1$ lát cắt sinh ra nó (@thm:lbd-maps).
- Với một lược đồ kiểu hữu hạn trên một vành Noether, $\mathcal{L}$ là dồi dào khi và chỉ khi một lũy thừa nào đó của nó là rất dồi dào (@thm:lbd-ample).
- Một cấu xạ đi qua phép nổ của $Z$ theo đúng một cách nếu nó làm cho iđêan của $Z$ trở thành khả nghịch (@thm:lbd-blow-up).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Pic}(X)$ | nhóm các bó khả nghịch trên $X$ sai khác đẳng cấu | @sec:lbd-picard |
| $\mathcal{L}^\vee$ | đối ngẫu của một bó khả nghịch | @sec:lbd-picard |
| $v_Y(f)$ | cấp của $f$ dọc theo ước nguyên tố $Y$ | @sec:lbd-weil |
| $\operatorname{Div}(X)$, $\operatorname{Cl}(X)$ | nhóm các ước Weil và nhóm lớp | @sec:lbd-weil |
| $\operatorname{div} f$ | ước của một hàm hữu tỉ | @sec:lbd-weil |
| $D \sim E$ | tương đương tuyến tính của các ước | @sec:lbd-weil |
| $\mathcal{K}$ | bó hằng của trường hàm | @sec:lbd-cartier |
| $\mathcal{O}_X(D)$ | bó của một ước Cartier | @sec:lbd-cartier |
| $1_D$ | lát cắt chính tắc của $\mathcal{O}_X(D)$ | @sec:lbd-cartier |
| $Z(s)$ | lược đồ không điểm của một lát cắt | @sec:lbd-cartier |
| $[D]$ | ước Weil của một ước Cartier | @sec:lbd-factorial |
| $(s_0 : \dots : s_n)$ | cấu xạ đến $\mathbb{P}^n$ mà các lát cắt cho | @sec:lbd-maps |
| $\mathcal{O}(a, b)$ | bó $p^\ast\mathcal{O}(a) \otimes q^\ast\mathcal{O}(b)$ trên một tích của các không gian xạ ảnh | @sec:lbd-ample |
| $\mathcal{I}\mathcal{O}_T$ | bó iđêan của nghịch ảnh của một lược đồ con đóng | @sec:lbd-blow-up |
| $\deg(D)$ | bậc của một ước trên một đường cong | @sec:lbd-computing |
