---
title: "Một vật chịu tải"
source: content/N11-elliptic-equations/12-elliptic-systems/01-esy-opening.md
source_hash: "3e1498d8"
translator: agent
reviewed_by: ""
---

## Lực bên trong một vật

Một vật đàn hồi lấp đầy tập mở $U \subset \mathbb{R}^3$. Dưới tác dụng của tải, điểm $x$ chuyển tới $x + u(x)$. *Độ dời* $u = (u^1, u^2, u^3)$ nhỏ, và các đạo hàm của nó cũng nhỏ.

Tịnh tiến cả vật thì không cần lực, và quay cả vật cũng vậy. Chỉ có sự thay đổi các độ dài mới tốn năng lượng. Xét tới cấp một, bình phương khoảng cách giữa $x$ và $x + tq$ thay đổi một lượng $2t^2 \, (\nabla u \, q) \cdot q$. Chỉ phần đối xứng của $\nabla u$ có vai trò trong tích này. Đó là *biến dạng*
$$ e(u) = \tfrac12 \big( \nabla u + (\nabla u)^T \big) , \qquad e(u)_{ij} = \tfrac12 ( \partial_i u^j + \partial_j u^i ) . $$ {#eq:esy-strain}
Với một vật liệu không có hướng ưu tiên, lực trong vật được mô tả bằng *ứng suất*, một ma trận đối xứng phụ thuộc tuyến tính vào biến dạng:
$$ \sigma(u) = \lambda \, (\operatorname{div} u) \, I + 2\mu \, e(u) . $$ {#eq:esy-stress}
Các số $\lambda$ và $\mu$ là *các hằng số Lamé* của vật liệu. Nếu một lực có mật độ $f$ tác dụng lên vật, thì điều kiện cân bằng lực là $-\operatorname{div} \sigma(u) = f$, mỗi hàng cho một phương trình. Đây là các phương trình của **đàn hồi tuyến tính**. Khi $\lambda$ và $\mu$ là hằng, chúng trở thành
$$ -\mu \, \Delta u - (\lambda + \mu) \, \nabla \operatorname{div} u = f . $$ {#eq:esy-elasticity}

Phương trình thứ nhất là $-\mu \, \Delta u^1 - (\lambda + \mu) \, \partial_1 (\partial_1 u^1 + \partial_2 u^2 + \partial_3 u^3) = f^1$. Nó chứa cả ba hàm chưa biết. Ta không thể giải nó trước rồi mới tới các phương trình kia, trừ khi $\lambda + \mu = 0$.

## Hệ ở dạng yếu

::: definition def:esy-system (Hệ tuyến tính ở dạng divergence)
Cho $U \subset \mathbb{R}^n$ là một tập mở. Với $u \colon U \to \mathbb{R}^N$, gradient $\nabla u$ là ma trận $N \times n$ có phần tử $\partial_i u^\alpha$ ở hàng $\alpha$ và cột $i$. Cho $A_{ij}^{\alpha\beta}$, với $1 \le i, j \le n$ và $1 \le \alpha, \beta \le N$, là các hàm đo được và bị chặn trên $U$. Tại mỗi $x$, chúng xác định một ánh xạ tuyến tính $A = A(x)$ trên các ma trận $N \times n$,
$$ (A \xi)_i^\alpha = \sum_{j, \beta} A_{ij}^{\alpha\beta} \, \xi_j^\beta , \qquad |A \xi| \le a_1 |\xi| . $$ {#eq:esy-coefficients}
Cho $f \in L^2(U; \mathbb{R}^N)$ và $F \in L^2(U; \mathbb{R}^{N \times n})$. Một hàm $u \in H^1(U; \mathbb{R}^N)$ là một *nghiệm yếu* của $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ trong $U$ nếu
$$ \int_U A \nabla u : \nabla \varphi \, dx = \int_U (f \cdot \varphi + F : \nabla \varphi) \, dx \qquad \text{với mọi } \varphi \in H_0^1(U; \mathbb{R}^N) . $$ {#eq:esy-weak}
Viết theo thành phần, đây là $-\sum_{i, j, \beta} \partial_i \big( A_{ij}^{\alpha\beta} \, \partial_j u^\beta \big) = f^\alpha - \sum_i \partial_i F_i^\alpha$ với $\alpha = 1, \dots, N$.
:::

Ta nói tới một **hệ eliptic** nếu $A$ thỏa mãn một trong hai điều kiện của @sec:esy-ellipticity. Khi $N = 1$, ánh xạ $A$ là ma trận của @def:ewk-elliptic, và ta có một phương trình. Không gian $H^1(U; \mathbb{R}^N)$ gồm các hàm có mọi thành phần thuộc $H^1(U)$. Mọi định lý về không gian Sobolev đều đúng cho nó, theo từng thành phần. Theo @prop:ewk-dual, vế phải của @eq:esy-weak là một phiếm hàm bị chặn của $\varphi$.

::: example ex:esy-elastic-coefficients (Các hệ số đàn hồi)
Với một ma trận $\xi$ trong trường hợp $N = n$, đặt $\operatorname{sym} \xi = \frac12 (\xi + \xi^T)$ và $\operatorname{tr} \xi = \sum_i \xi_i^i$. Các phương trình đàn hồi có
$$ A \xi = \lambda (\operatorname{tr} \xi) I + 2\mu \operatorname{sym} \xi , \qquad A_{ij}^{\alpha\beta} = \lambda \, \delta_{i\alpha} \delta_{j\beta} + \mu \, ( \delta_{ij} \delta_{\alpha\beta} + \delta_{i\beta} \delta_{j\alpha} ) , $$ {#eq:esy-lame-coefficients}
trong đó $\delta_{ij}$ bằng $1$ khi $i = j$ và bằng $0$ trong các trường hợp khác. Dạng toàn phương là $A \xi : \xi = \lambda (\operatorname{tr} \xi)^2 + 2\mu |\operatorname{sym} \xi|^2$. Nếu $u$ và $\varphi$ là các độ dời, thì $A \nabla u : \nabla \varphi = \sigma(u) : e(\varphi)$.
:::

Những công cụ nào của cuốn sách này vẫn dùng được nếu ta viết $\mathbb{R}^N$ thay cho $\mathbb{R}$? Bảng sau là kế hoạch của chương.

| Công cụ | Một phương trình | Với hệ |
| --- | --- | --- |
| Năng lượng và định lý Lax-Milgram | Chương 3 | có, nếu dạng cưỡng bức (@sec:esy-ellipticity, @sec:esy-elasticity) |
| Caccioppoli, tỉ sai phân | Chương 4 | có (@sec:esy-linear) |
| Nguyên lý cực đại | Chương 5 | không (@exr:esy-no-maximum) |
| Đóng băng hệ số | Chương 6 | có (@sec:esy-linear) |
| Gehring và Meyers | Chương 7 | có (@sec:esy-partial) |
| De Giorgi, Nash và Moser | Chương 9 | không, khi $n \ge 3$ (@sec:esy-counterexample) |

::: check chk:esy-opening
1. Viết @eq:esy-elasticity cho mặt phẳng, $n = N = 2$, thành hai phương trình.
2. Biến dạng và ứng suất của phép tịnh tiến $u(x) = b$ là gì? Của $u(x) = \varepsilon x$ là gì?
3. Với $N = 2$, lấy $A \xi = \xi$. Hệ gồm hai phương trình nào?
:::
