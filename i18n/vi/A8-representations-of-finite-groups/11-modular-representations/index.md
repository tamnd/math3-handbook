---
title: "Bước đầu về biểu diễn modular"
source: content/A8-representations-of-finite-groups/11-modular-representations/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Định lý Maschke cần $|G| \ne 0$ trong $k$. Lý thuyết còn lại gì khi đặc số $p$ của $k$ chia hết $|G|$? Khi đó một **biểu diễn modular** của $G$ là một $k[G]$-môđun. Các môđun con không nhất thiết có phần bù, và các môđun đơn không còn cho biết toàn bộ câu chuyện. Ngay cả $S_3$ tác động trên $k^3$ cũng có hành vi khác nhau trên $\mathbb{F}_2$ và trên $\mathbb{F}_3$ (@fig:modr-opening).

::: figure fig:modr-opening {fig=a8-modr-opening width=0.95}
Các môđun con của môđun hoán vị $k^3$ của $S_3$. Trên $\mathbb{F}_2$, chúng tạo thành một hình thoi, và $k^3 = L \oplus V_0$. Trên $\mathbb{F}_3$, chúng tạo thành một xích, với các thương $1$, $\operatorname{sgn}$ và $1$, và đường thẳng $L$ của $(1, 1, 1)$ không có phần bù.
:::

Chương này nghiên cứu $k[G]$ qua căn của nó, các môđun đơn của nó và các môđun không phân tích được chính của nó. Brauer đếm các môđun đơn bằng các lớp $p$-chính quy, và ông nâng các trị riêng của chúng lên $\mathbb{C}$ để được các đặc trưng Brauer. Phép rút gọn modulo $p$ khi đó nối các đặc trưng thường với các đặc trưng Brauer qua ma trận phân tích $D$. Ma trận Cartan là $C = D^{\mathsf T}D$, và các khối tách cả hai ma trận này. Một gói Go quay các môđun con trên $\mathbb{F}_p$, tính các đặc trưng Brauer, và tìm $D$ và $C$ cho $S_3$, $S_4$ và $S_5$.

## Mục tiêu

Sau chương này, bạn có thể:

- phân tích một môđun của $C_p$ trong đặc số $p$, và giải thích vì sao định lý Maschke không còn đúng;
- tìm căn và các môđun đơn của một đại số nhóm nhỏ;
- đếm các môđun đơn bằng các lớp $p$-chính quy;
- tính các đặc trưng Brauer và các ma trận phân tích của các nhóm nhỏ;
- tìm các ma trận Cartan và các khối, và nhận ra các khối có khuyết không.

## Kiến thức cần có

Từ tập này, bạn cần định lý Maschke (@thm:msk-maschke, @prop:msk-converse), các lũy đẳng trung tâm (@thm:chor-central-idempotents), và các bảng đặc trưng của $S_3$ và $S_4$ (Chương 4). Bạn cũng cần các sự kiện về số nguyên đại số của Chương 7 (@prop:bpq-rational, @thm:bpq-degree-divides). Từ A6, bạn cần định lý Krull-Schmidt (Chương 9), [[jacobson-radical|căn Jacobson]] và các [[principal-indecomposable-module|môđun không phân tích được chính]] (Chương 12), và các vành chia hữu hạn (Chương 13). Từ A4, bạn cần các đa thức chia đường tròn modulo một số nguyên tố (Chương 6) và các [[jordan-block|khối Jordan]] (Chương 10).
