---
title: Tóm tắt
source: content/A5-galois-theory/06-galois-fundamental-theorem/summary.md
source_hash: "18e8f3a2"
translator: agent
reviewed_by: ""
---

- Nhóm Galois $\operatorname{Gal}(L/K)$ của một mở rộng hữu hạn là nhóm các $K$-tự đẳng cấu của nó (@def:ftgt-galois-group). Nhóm $\operatorname{Gal}(f)$ của một đa thức tách được là nhóm của trường phân rã của nó, và nhóm này tác động trung thành lên các nghiệm (@def:ftgt-poly-group). Các nghiệm của một nhân tử bất khả quy tạo thành một quỹ đạo, nên $f$ bất khả quy đúng khi tác động là bắc cầu, và khi đó $\deg f$ chia hết $\lvert\operatorname{Gal}(f)\rvert$ (@prop:ftgt-transitive).
- Các ví dụ xuyên suốt là $V_4$ với $\mathbb{Q}(\sqrt 2, \sqrt 3)$, $S_3$ với $\mathbb{Q}(\sqrt[3]{2}, \omega)$, nhóm cyclic cấp $n$ với $\mathbb{F}_{p^n}/\mathbb{F}_p$, và $(\mathbb{Z}/7)^\times$ với $\mathbb{Q}(\zeta_7)$ (@ex:ftgt-four-groups).
- Trường cố định $L^H$ của một nhóm $H$ các tự đẳng cấu là tập các phần tử được mọi $h \in H$ giữ cố định (@def:ftgt-fixed-field). Các đặc trưng phân biệt của một nhóm vào một trường thì độc lập tuyến tính (@thm:ftgt-dedekind). Với một nhóm hữu hạn $H$, $[L : L^H] = \lvert H\rvert$ và $\operatorname{Gal}(L/L^H) = H$ (@thm:ftgt-artin).
- Một mở rộng hữu hạn là Galois khi nó chuẩn tắc và tách được (@def:ftgt-galois-extension). Điều này đúng khi và chỉ khi $L$ là trường phân rã của một đa thức tách được, khi và chỉ khi $\lvert\operatorname{Aut}(L/K)\rvert = [L : K]$, và khi và chỉ khi trường cố định của $\operatorname{Aut}(L/K)$ là $K$ (@thm:ftgt-galois-equiv). Đa thức tối tiểu của $\alpha$ là tích các $x - \sigma(\alpha)$ trên quỹ đạo của nó (@prop:ftgt-orbit-minpoly). $L/E$ là Galois với mọi trường trung gian $E$ (@prop:ftgt-galois-over-intermediate).
- Định lý cơ bản: với $L/K$ Galois hữu hạn có nhóm $G$, $H \mapsto L^H$ và $E \mapsto \operatorname{Gal}(L/E)$ là các song ánh ngược nhau và đảo chiều bao hàm. $[L : E] = \lvert\operatorname{Gal}(L/E)\rvert$ và $[E : K]$ là chỉ số. $E/K$ là Galois đúng khi $\operatorname{Gal}(L/E)$ chuẩn tắc trong $G$, và khi đó $\operatorname{Gal}(E/K) \cong G/\operatorname{Gal}(L/E)$ (@thm:ftgt-fundamental). Các trường liên hợp ứng với các nhóm con liên hợp (@prop:ftgt-conjugate-fields).
- Một phần tử sinh của $L^H$ là một tổng quỹ đạo, tức là tổng các $h(\alpha)$ phân biệt với $h \in H$, của một $\alpha$ thích hợp, và nó được kiểm tra bằng bậc của đa thức tối tiểu của nó (@alg:ftgt-fixed-generator). $\mathbb{Q}(\sqrt 2, \sqrt 3)$ có năm trường trung gian (@prop:ftgt-v4), và $\mathbb{Q}(\sqrt[3]{2}, \omega)$ có sáu, trong đó $\mathbb{Q}(\omega)$ là trường duy nhất nằm thực sự giữa $\mathbb{Q}$ và $L$ mà Galois trên $\mathbb{Q}$ (@prop:ftgt-s3).
- Trường phân rã của $x^4 - 2$ có bậc 8 và nhóm $D_4$, tác động lên hình vuông các nghiệm. Mười nhóm con của nó cho mười trường, trong đó có $\mathbb{Q}(\sqrt 2)$, $\mathbb{Q}(i)$, $\mathbb{Q}(i\sqrt 2)$, $\mathbb{Q}(\sqrt[4]{2})$ và $\mathbb{Q}((1 + i)\sqrt[4]{2})$ (@prop:ftgt-d4).
- Mọi đa thức phức khác hằng đều có một nghiệm phức (@thm:ftgt-fta). Chứng minh dùng một 2-nhóm con Sylow, các nghiệm thực của các đa thức thực bậc lẻ, và các căn bậc hai trong $\mathbb{C}$.
- Một số đại số $z \in \mathbb{C}$ là dựng được đúng khi trường phân rã của đa thức tối tiểu của nó có bậc là một lũy thừa của 2 (@thm:ftgt-constructible-2group).
- Với $L/K$ Galois và $F$ bất kỳ, $\operatorname{Gal}(LF/F) \cong \operatorname{Gal}(L/L \cap F)$. Khi $F/K$ cũng là Galois, $\operatorname{Gal}(LF/K)$ nhúng vào tích của hai nhóm, và phép nhúng là toàn ánh đúng khi $L \cap F = K$ (@prop:ftgt-compositum).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Gal}(.)$ | nhóm Galois của một mở rộng $L/K$, viết $\operatorname{Gal}(L/K)$, hoặc của một đa thức tách được $f$, viết $\operatorname{Gal}(f)$ | @sec:ftgt-group |
| $L^{H}$ | trường cố định của một nhóm $H$ các tự đẳng cấu của một trường $L$ | @sec:ftgt-fixed |
