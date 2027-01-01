---
title: "Điều kiện Mal'cev và các đa tạp có tương đẳng giao hoán"
source: content/A14-lattices-universal-algebra/08-malcev-conditions/index.md
source_hash: "19dd8580"
translator: agent
reviewed_by: ""
---

Trong một nhóm, hai tương đẳng giao hoán với nhau. Một đường đi gồm một bước theo tương đẳng này rồi một bước theo tương đẳng kia có thể đi các bước đó theo thứ tự ngược lại. Trong một dàn, điều này có thể sai. Chương này tìm nguyên nhân. Một đa tạp các đại số có các tương đẳng giao hoán với nhau trong mọi đại số của nó khi và chỉ khi nó có một hạng thức $p(x, y, z)$ thỏa mãn $p(x, x, y) \approx y$ và $p(x, y, y) \approx x$. Đây là định lý Mal'cev, và chứng minh của định lý đọc ra hạng thức đó từ một đại số tự do trên ba phần tử sinh. Cùng phương pháp đó biến các tính chất khác của dàn tương đẳng thành sự tồn tại của các hạng thức thỏa mãn các đồng nhất thức. Các phát biểu này là các điều kiện Mal'cev. @fig:mlc-opening cho thấy hai tương đẳng của một dàn không giao hoán với nhau.

::: figure fig:mlc-opening {fig=a14-mlc-opening width=0.85}
Hai tương đẳng $\theta$ và $\varphi$ của xích $\mathbf{3}$, vẽ thành các phân hoạch. Đường đi $0 \mathrel{\theta} 1 \mathrel{\varphi} 2$ đi một bước $\theta$ rồi một bước $\varphi$. Không có đường đi nào từ $0$ đến $2$ đi bước $\varphi$ trước, vì $\{0\}$ là một lớp của $\varphi$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính các tích quan hệ của các tương đẳng, và dùng các tương đẳng giao hoán với nhau để tính hội và để chứng minh tính môđula;
- chứng minh định lý Mal'cev, và tìm các hạng thức Mal'cev cho nhóm, vành, tựa nhóm và đại số Boole;
- chứng minh định lý của Hagemann và Mitschke về các đa tạp $n$-giao hoán;
- phát biểu một điều kiện Mal'cev, và kiểm tra một điều kiện Mal'cev mạnh trên đại số tự do của một đa tạp hoặc trên một đại số hữu hạn;
- chứng minh bổ đề dịch chuyển và định lý Day, và kiểm tra điều kiện hạng thức cho các đại số abel.

## Kiến thức cần có

Từ A3, bạn cần [[group|nhóm]] và [[normal-subgroup|nhóm con chuẩn tắc]] (@def:hom-normal). Từ A4, bạn cần [[ring|vành]], [[ideal|iđêan]] (@def:rng-ideal) và [[module|môđun]]. Từ F1, bạn cần [[equivalence-relation|quan hệ tương đương]]. Từ F2, bạn cần [[boolean-algebra|đại số Boole]] (@def:bool-algebra, @prop:bool-laws). Từ Chương 2, bạn cần các dàn môđula (@def:mdi-modular). Từ Chương 6, bạn cần [[algebra-congruence|tương đẳng]], [[congruence-lattice|dàn tương đẳng]] và [[unary-polynomial|đa thức một ngôi]] (@thm:alc-con-algebraic, @prop:alc-principal). Từ Chương 7, bạn cần [[variety-of-algebras|đa tạp các đại số]], [[term-operation|phép toán hạng thức]], [[identity-of-algebras|đồng nhất thức]] và [[relatively-free-algebra|đại số tự do]] (@thm:hsp-free-universal, @prop:hsp-free-identities).
