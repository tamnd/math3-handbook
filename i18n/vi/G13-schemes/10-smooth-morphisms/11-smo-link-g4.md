---
title: "Liên kết: các phép ngập trên ℂ"
source: content/G13-schemes/10-smooth-morphisms/11-smo-link-g4.md
source_hash: "754aba8d"
translator: agent
reviewed_by: ""
---

Mục này dành cho những bạn đọc đã biết các đa tạp từ G4. Không chương nào về sau phụ thuộc vào nó.

## Cấu xạ trơn và phép ngập {#sec:smo-link-g4-submersions link=G4}

Mọi lược đồ trong mục này có kiểu hữu hạn trên $\mathbb{C}$. Với $X = V(h_1, \dots, h_m) \subseteq \mathbb{A}^N_{\mathbb{C}}$, tập $X(\mathbb{C})$ các điểm đóng là một tập con của $\mathbb{C}^N$ và có tôpô thông thường. Một cấu xạ giữa hai lược đồ như vậy được cho bởi các đa thức, nên nó liên tục trên các điểm phức. Do đó tôpô không phụ thuộc vào phép nhúng, và ta có thể dán nó cho mọi $X$. Nếu $X$ trơn trên $\mathbb{C}$ thì $X(\mathbb{C})$ là một đa tạp phức. Với các đa tạp đại số afin, đây là Mục 5.8 của G7 (@sec:tspc-link-g4). Sau đây là khẳng định tương đối.

::: proposition prop:smo-submersion (Phép ngập) {lean="none: phát biểu so sánh với các phép ngập của G4, một liên hệ được để lại cho một lượt sau"}
Cho $f : X \to S$ là một cấu xạ của các lược đồ trơn trên $\mathbb{C}$ và $x \in X(\mathbb{C})$. Khi đó $f$ trơn tại $x$ khi và chỉ khi ánh xạ chỉnh hình $X(\mathbb{C}) \to S(\mathbb{C})$ là một phép ngập tại $x$. Trong trường hợp này, gần $x$ và trong các tọa độ địa phương thích hợp, nó là một phép chiếu $\mathbb{C}^{e + d} \to \mathbb{C}^e$, trong đó $d$ là số chiều tương đối. Nếu $f$ là étale tại $x$ thì nó là một ánh xạ song chỉnh hình từ một lân cận của $x$ lên một tập mở.
:::

*Từ trơn đến phép ngập.* Gần $s = f(x)$, cho $S = V(h) \subseteq \mathbb{C}^m$. Gần $x$, cho $X$ được xác định trên $S$ bởi các phương trình $f_1, \dots, f_r$ theo $x_1, \dots, x_n$, như trong @eq:smo-standard. Các hệ số của các $f_i$ là các đa thức theo các tọa độ $c \in \mathbb{C}^m$. Vậy ta có thể xem các $f_i$ là các đa thức trên $\mathbb{C}^m \times \mathbb{C}^n$. Ma trận $(\partial f_i/\partial x_j)_{i, j \le r}$ khả nghịch tại $x$. Theo N2, @thm:implicit-function, gần $x$ các phương trình $f_1 = \dots = f_r = 0$ tương đương với
$$ (x_1, \dots, x_r) = G(c, x_{r + 1}, \dots, x_n) $$
với một ánh xạ khả vi $G$. Như trong G7, đạo hàm của nó là tuyến tính trên $\mathbb{C}$, nên $G$ là chỉnh hình. Do đó gần $x$ không gian $X(\mathbb{C})$ là tích của một tập mở trong $S(\mathbb{C})$ và một tập mở trong $\mathbb{C}^{n - r}$, và $f$ là phép chiếu. Đây là một phép ngập (G4, @def:sie-submersion). Với $n = r$, nó là song chỉnh hình địa phương.

*Từ phép ngập đến trơn.* Phần này chỉ dùng đại số. Không gian tiếp xúc của $X(\mathbb{C})$ tại $x$ là đối ngẫu của $\Omega_{X/\mathbb{C}} \otimes \kappa(x)$. Vậy $f$ là một phép ngập tại $x$ khi và chỉ khi $\Omega_{S/\mathbb{C}} \otimes \kappa(s) \to \Omega_{X/\mathbb{C}} \otimes \kappa(x)$ là đơn ánh. Cho $t_1, \dots, t_e$ là các tọa độ étale của $S$ tại $s$. Khi đó các $d(f^\flat(t_i))$ độc lập tại $x$. Ta thêm các hàm $g_1, \dots, g_d$ và được các tọa độ étale của $X$ tại $x$ (@thm:smo-etale-local). Vậy gần $x$ và $s$, cả $X$ và $S \times \mathbb{A}^d$ là étale trên $\mathbb{A}^{e + d}$. Theo @exr:smo-etale-maps, cấu xạ $(f, g) : X \to S \times \mathbb{A}^d$ là étale. Hợp thành của nó với phép chiếu lên $S$ là $f$, và hợp thành này là trơn.

Ta đã dùng gì từ bên ngoài? Từ N2, ta dùng định lý hàm ẩn cho các hàm thực. Từ giải tích phức, ta dùng việc một ánh xạ khả vi có đạo hàm tuyến tính phức là chỉnh hình. Từ G4, ta dùng các bản đồ và các phép ngập. Theo định lý hạng của G4 (@thm:sie-rank-theorem), mỗi phép ngập của các đa tạp về mặt địa phương là một phép chiếu. Trong hình học đại số, một cấu xạ étale giữ vai trò của bản đồ (@thm:smo-etale-local), vì các tập mở Zariski quá lớn để làm bản đồ.

::: example ex:smo-link-power (Ánh xạ lũy thừa)
Cấu xạ $z \mapsto z^n$ từ $\mathbb{G}_m$ đến chính nó là étale trên $\mathbb{C}$. Trên các điểm phức, mỗi điểm của đích có một đĩa nhỏ mà trên đó ánh xạ là $n$ bản sao của đĩa. Trong tôpô Zariski, một tập mở khác rỗng $U$ của đích luôn có nghịch ảnh liên thông, với mỗi $n$, vì $\mathbb{G}_m$ là bất khả quy.
:::

::: check chk:smo-link-g4
1. Ánh xạ $(x, y) \mapsto x^2 + y^2$ từ $\mathbb{C}^2$ đến $\mathbb{C}$ có là một phép ngập tại $(1, i)$ không? Thớ qua điểm này là đường cong nào?
2. Ánh xạ $x \mapsto x^3$ từ $\mathbb{R}$ đến $\mathbb{R}$ là một phép đồng phôi. Xem như một cấu xạ của $\mathbb{A}^1_{\mathbb{R}}$, ánh xạ $x \mapsto x^3$ có étale tại $0$ không?
:::
