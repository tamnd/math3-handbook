---
title: "Tóm tắt"
source: content/F8-model-theory/01-structures-theories/summary.md
source_hash: "0f68ae93"
translator: agent
reviewed_by: ""
---

- Một cấu trúc con sơ cấp giữ nguyên chân trị của mỗi công thức về các phần tử của nó. Một cấu trúc con có thể đẳng cấu với toàn bộ cấu trúc mà không phải là sơ cấp (@ex:mstr-even-integers).
- Cấu trúc $\mathfrak{M}_A$ là $\mathfrak{M}$ cùng với các tên cho các phần tử của $A$ (@def:mstr-expansion). Điều gì một lý thuyết nói về một hằng mới, nó cũng nói về mọi phần tử (@lem:mstr-new-constants).
- Sai khác một đẳng cấu, một mô hình của sơ đồ nguyên tử của $\mathfrak{M}$ là một mở rộng của $\mathfrak{M}$, và một mô hình của sơ đồ sơ cấp là một mở rộng sơ cấp (@prop:mstr-diagram).
- Một ánh xạ sơ cấp bộ phận mở rộng được thành một phép nhúng sơ cấp của toàn bộ cấu trúc, nếu cấu trúc đích được phép lớn lên (@thm:mstr-extend-map). Vậy các cấu trúc tương đương sơ cấp có một mở rộng sơ cấp chung (@cor:mstr-common-extension).
- Hợp của một xích sơ cấp là một mở rộng sơ cấp của mỗi cấu trúc trong xích (@thm:mstr-elementary-chain).
- Một cấu trúc có các cấu trúc con sơ cấp chứa một tập $X$ cho trước, ở mỗi cỡ kể từ $\lvert X \rvert + \lvert \mathcal{L} \rvert$ cho đến cỡ của cấu trúc ấy (@thm:mstr-downward). Một lý thuyết có một mô hình vô hạn thì có một mô hình ở mỗi cỡ kể từ $\lvert \mathcal{L} \rvert$ trở lên (@cor:mstr-each-size).
- Một lý thuyết có mô hình, không có mô hình hữu hạn, và có đúng một mô hình ở một cỡ $\kappa \geq \lvert \mathcal{L} \rvert$ nào đó thì đầy đủ (@thm:mstr-vaught). Kết quả này bao gồm các tập vô hạn, các không gian vectơ, các thứ tự trù mật và các trường đóng đại số (@prop:mstr-spectra).
- Các phép lấy $\operatorname{dcl}$ và $\operatorname{acl}$ là các toán tử bao đóng có tính hữu hạn (@prop:mstr-closure-rules), và chúng không thay đổi trong một mở rộng sơ cấp (@prop:mstr-closure-extension).
- Cấu trúc $\mathfrak{M}^{\mathrm{eq}}$ có thêm các phần tử là các lớp của những quan hệ tương đương định nghĩa được. Một công thức về các lớp là một công thức về các đại diện (@prop:mstr-eq-formulas).
- Một mã là một bộ phần tử thực thay cho một lớp. Một trường có mã cho các cặp (@ex:mstr-codes-field), còn một tập vô hạn thì không có mã nào cho các cặp gồm hai phần tử khác nhau (@prop:mstr-pairs).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varphi(\mathfrak{M})$ | tập các bộ trong $\mathfrak{M}$ thỏa mãn $\varphi$ | @sec:mstr-opening |
| $\operatorname{Th}(\mathfrak{M})$ | tập các câu đúng trong $\mathfrak{M}$ | @sec:mstr-opening |
| $\lvert \mathcal{L} \rvert$ | số công thức của $\mathcal{L}$, ít nhất là $\aleph_0$ | @sec:mstr-opening |
| $\mathcal{L}(A)$ | $\mathcal{L}$ cùng với một hằng $c_a$ cho mỗi $a \in A$ | @sec:mstr-expansions |
| $\mathfrak{M}_A$ | $\mathfrak{M}$ cùng với các tên $c_a$ cho $a \in A$ | @sec:mstr-expansions |
| $\operatorname{Diag}(\mathfrak{M})$ | sơ đồ nguyên tử của $\mathfrak{M}$ | @sec:mstr-diagrams |
| $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{M})$ | sơ đồ sơ cấp của $\mathfrak{M}$ | @sec:mstr-diagrams |
| $I(T, \kappa)$ | số mô hình của $T$ ở cỡ $\kappa$, sai khác một đẳng cấu | @sec:mstr-vaught |
| $\operatorname{dcl}(A)$ | bao đóng định nghĩa được của $A$ | @sec:mstr-closure |
| $\operatorname{acl}(A)$ | bao đóng đại số của $A$ trong một cấu trúc | @sec:mstr-closure |
| $\mathfrak{M}^{\mathrm{eq}}$ | $\mathfrak{M}$ cùng với các phần tử ảo của nó | @sec:mstr-imaginaries |
| $T^{\mathrm{eq}}$ | lý thuyết của các cấu trúc $\mathfrak{M}^{\mathrm{eq}}$ | @sec:mstr-imaginaries |
| $\pi_E$ | ánh xạ đưa một bộ tới lớp $a / E$ của nó | @sec:mstr-imaginaries |
