---
title: "Tóm tắt"
source: content/A14-lattices-universal-algebra/05-ordered-groups-holder/summary.md
source_hash: "308ef7f3"
translator: agent
reviewed_by: ""
---

- Nhóm $\mathbb{Z} \times \mathbb{Z}$ với thứ tự từ điển không có đồng cấu đơn ánh nào vào $\mathbb{R}$ bảo toàn thứ tự.
- Một nhóm sắp thứ tự bộ phận có một thứ tự được cả hai phép nhân bảo toàn. Các thứ tự như thế tương ứng với các nón dương $P$, với $PP \subseteq P$, $P \cap P^{-1} = \{1\}$ và $gPg^{-1} = P$. Thứ tự là toàn phần khi và chỉ khi $P \cup P^{-1} = G$ (@prop:ogh-cone).
- Trong một l-nhóm, $x \wedge y = x(x \vee y)^{-1} y$, và dàn là dàn phân phối (@thm:ogh-l-group-distributive). Một l-nhóm không có phần tử có cấp hữu hạn nào khác $1$ (@prop:ogh-torsion-free).
- Một nhóm sắp thứ tự Archimedes có một phần tử nhỏ nhất lớn hơn $1$ là một bản sao của $\mathbb{Z}$ (@prop:ogh-discrete). Khi không có phần tử nhỏ nhất lớn hơn $1$, mỗi $g > 1$ có một $f > 1$ thỏa mãn $f^2 \le g$ (@lem:ogh-halves).
- Định lý Hölder: một nhóm sắp thứ tự Archimedes là nhóm abel, và $\varphi_e(g) = \sup \{ m/n : e^m \le g^n \}$ nhúng nó vào $(\mathbb{R}, +)$ (@thm:ogh-holder). Hai phép nhúng sai khác nhau một hệ số dương (@prop:ogh-holder-unique).
- Các nhóm con lồi của một nhóm sắp thứ tự tạo thành một xích (@exr:ogh-chain), và nhóm thương theo một nhóm con chuẩn tắc lồi là nhóm sắp thứ tự (@prop:ogh-quotient). Định lý Hahn nhúng mỗi nhóm abel sắp thứ tự vào một nhóm từ điển các hàm thực trên các lớp Archimedes của nó (@thm:ogh-hahn, chỉ phát biểu).
- Một nhóm abel là sắp thứ tự được khi và chỉ khi nó không xoắn. Chứng minh sắp thứ tự một cơ sở của một không gian vectơ trên $\mathbb{Q}$, với hai lần dùng tiên đề chọn (@thm:ogh-levi).
- Một trường sắp thứ tự Archimedes chỉ có đúng một đồng cấu vành vào $\mathbb{R}$ bảo toàn thứ tự (@prop:ogh-archimedean-field). Trường $\mathbb{R}(x)$, với $x$ lớn hơn mọi số thực, không phải là trường Archimedes.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G^+$ | nón dương của một nhóm sắp thứ tự bộ phận $G$ | @sec:ogh-po-groups |
| $x \vee y$, $x \wedge y$ | cận trên nhỏ nhất và cận dưới lớn nhất trong một l-nhóm | @sec:ogh-l-groups |
| $g^+$, $g^-$ | phần dương $g \vee 1$ và phần âm $g^{-1} \vee 1$ | @sec:ogh-l-groups |
| $\varphi_e$ | ánh xạ Hölder với đơn vị $e$ | @sec:ogh-holder |
| $m_n(g)$ | số nguyên $m$ thỏa mãn $e^m \le g^n < e^{m+1}$ | @sec:ogh-holder |
| $C_g$ | nhóm con lồi nhỏ nhất chứa $g > 0$ | @sec:ogh-convex |
