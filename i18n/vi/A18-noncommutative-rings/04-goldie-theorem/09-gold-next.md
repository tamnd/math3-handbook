---
title: "Tiếp theo là gì"
source: content/A18-noncommutative-rings/04-goldie-theorem/09-gold-next.md
source_hash: "778c183b"
translator: agent
reviewed_by: ""
---

Mục này chỉ phát biểu, không chứng minh, hai kết quả vượt ra ngoài các vành nửa nguyên tố và ra ngoài các vành các thương, và cho biết cuốn sách dùng định lý Goldie ở đâu.

## Các vành không nửa nguyên tố

Một vành Noether trái $R$ không nhất thiết nửa nguyên tố. Căn nguyên tố $N = \operatorname{Nil}_*(R)$ của nó lũy linh theo @thm:prsr-minimal-primes, và $R/N$ là nửa nguyên tố và Noether trái, nên $R/N$ có một vành các thương nửa đơn. Định lý Small cho biết khi nào chính $R$ có một vành các thương Artin. Gọi $C$ là tập các phần tử chính quy của $R$, và gọi $C(N)$ là tập các $c \in R$ sao cho $c + N$ chính quy trong $R/N$.

::: theorem thm:gold-small (Định lý Small) {lean="none: stated only; Mathlib has no prime radical of a noncommutative ring"}
Cho $R$ là một vành Noether trái, với $N$, $C$ và $C(N)$ như trên.

1. $C \subseteq C(N)$.
2. $R$ có một vành các thương trái Artin trái đối với $C$ khi và chỉ khi $C(N) \subseteq C$.
:::

Ta không chứng minh định lý này. Smith phát biểu nó cho các vành Noether phải và các thương phải. Phần 1 là Định lý 1.3 của ông, mà ông ghi công cho các bài giảng năm 1967 của Goldie, và phần 2 là Định lý 1.5 của ông, lấy từ bài báo của Small [@smith1972; @small1966]. Dạng trái suy ra bằng cách chuyển sang $R^{\mathrm{op}}$, vành này có cùng các phần tử chính quy và cùng căn nguyên tố. Trong @ex:gold-triangular-fractions, $N$ là iđêan các ma trận có đường chéo bằng không, và $T/N \cong \mathbb{Z} \times \mathbb{Z}$. Vậy $C(N)$ là tập các ma trận có $xz \neq 0$, và tập này chính là $C$. Phần 2 khớp với ví dụ: $T_2(\mathbb{Q})$ có số chiều hữu hạn trên $\mathbb{Q}$, nên nó là Artin trái.

## Các vành có vành các thương là một vành ma trận

Nếu $R$ là nguyên tố và Goldie trái, thì $Q(R) \cong M_n(D)$. Faith và Utumi đã chứng minh rằng $R$ cũng chứa một vành ma trận cùng cỡ. Nói bằng lời: có các ma trận đơn vị cơ sở của $Q(R)$ và một nhóm con cộng khác không $C_0$ của $D$, đóng với phép nhân, sao cho mỗi phần tử của $D$ có dạng $s^{-1} r$ với $r, s \in C_0$ và $s \neq 0$. Với các ma trận đơn vị cơ sở này, $R$ chứa mọi ma trận có phần tử trong $C_0$, và $R$ nằm trong tập mọi ma trận có phần tử trong $D$ [@faithutumi1965]. Ta theo dạng của định lý mà Lawrence dùng [@lawrence1975]. Không phải lúc nào cũng chọn được $C_0$ chứa $1$. Chẳng hạn, gọi $R$ là vành các ma trận nguyên có phần tử ở góc dưới bên trái là số chẵn. Vành này chứa mọi ma trận có phần tử trong $2\mathbb{Z}$, nên ta có thể lấy $C_0 = 2\mathbb{Z}$. Nhưng $R$ không chứa bộ ma trận đơn vị cơ sở $e_{ij}$ nào của $M_2(\mathbb{Q})$ với $e_{11} + e_{22} = 1$. Để thấy điều này, cho mỗi ma trận ứng với cặp hai phần tử trên đường chéo của nó, lấy modulo $2$. Đây là một đồng cấu vành từ $R$ vào vành giao hoán $\mathbb{F}_2 \times \mathbb{F}_2$. Trong vành đó, $e_{11} = e_{12} e_{21}$ và $e_{22} = e_{21} e_{12}$ có cùng ảnh $u$. Vì $e_{11} e_{22} = 0$, ta được $u = u^2 = 0$, và do đó $1 = u + u = 0$, mâu thuẫn.

## Tập sách đi tiếp về đâu

Chương 9 chứng minh định lý Posner. Một vành nguyên tố thỏa một đồng nhất thức đa thức là Goldie trái và Goldie phải, và khi đó ta nhận được vành các thương bằng cách chỉ nghịch đảo các phần tử khác không của tâm. Vậy với các vành này, có thể chọn các mẫu số của định lý Goldie nằm trong tâm.
