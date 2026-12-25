---
title: "Bài tập"
source: content/N8-fourier-analysis/09-finite-abelian-groups/exercises.md
source_hash: "7e8e8ccd"
translator: agent
reviewed_by: ""
---

::: exercise exr:fagr-z4 {level=1}
Viết bảng các đặc trưng của $\mathbb{Z}/4\mathbb{Z}$, và kiểm tra tính trực giao của $\chi_1$ và $\chi_3$ bằng cách cộng bốn số.
:::

::: exercise exr:fagr-indicator {level=1}
Cho $f$ bằng $1$ tại lớp $0$ của $\mathbb{Z}/N\mathbb{Z}$ và bằng $0$ tại các lớp khác. Tìm $\hat f$, và kiểm tra đẳng thức Plancherel cho nó.
:::

::: exercise exr:fagr-count-64 {level=1}
Biến đổi cơ số 2 cần bao nhiêu phép nhân phức trên $64$ điểm, theo quy tắc của Mục 9.6? So sánh với tổng trực tiếp.
:::

::: exercise exr:fagr-bits {level=2}
Tìm mọi đặc trưng của $(\mathbb{Z}/2\mathbb{Z})^3$. Có bao nhiêu đặc trưng nhận giá trị $1$ tại cả $(1, 1, 0)$ và $(0, 1, 1)$?
:::

::: exercise exr:fagr-mod-eight {level=2}
Chứng tỏ rằng mỗi phần tử của $(\mathbb{Z}/8\mathbb{Z})^\times$ có bình phương bằng $1$. Tìm các đặc trưng Dirichlet modulo $8$, và viết hàm chỉ thị của lớp $3$ thành một tổ hợp tuyến tính của chúng.
:::

::: exercise exr:fagr-circulant-row {level=2}
Tìm các trị riêng của ma trận tuần hoàn có hàng đầu $(2, -1, 0, -1)$, và một cơ sở trực chuẩn gồm các vectơ riêng của nó.
:::

::: exercise exr:fagr-walsh-square {level=2}
Chứng minh bằng quy nạp từ @eq:fagr-walsh-blocks, không dùng đặc trưng, rằng $W_n$ đối xứng và $W_n^2 = 2^n I$.
:::

::: exercise exr:fagr-six {level=2}
Tính các tổng không có thừa số của $a = (1, 2, 3, 4, 5, 6)$ bằng @eq:fagr-coprime-step với $p = 2$ và $q = 3$. Phương pháp này đếm bao nhiêu phép nhân, và tổng trực tiếp đếm bao nhiêu?
:::

::: exercise exr:fagr-cube-walk {level=2}
Một người đi bộ trên $(\mathbb{Z}/2\mathbb{Z})^n$ xuất phát tại $0$. Ở mỗi bước, người đó đứng yên với xác suất $\frac12$. Nếu không, người đó đổi một trong $n$ bit, mỗi bit với cùng xác suất.

1. Chứng tỏ rằng bước này nhân hệ số của $\chi_a$ với $1 - \frac{|a|}{n}$, trong đó $|a|$ là số các số một trong $a$.
2. Với $n = 3$, tìm xác suất $p_t(0)$ để ở tại $0$ sau $t$ bước. Kiểm tra trường hợp $t = 2$ bằng cách liệt kê các đường đi.
:::

::: exercise exr:fagr-poisson {level=3}
Cho $H$ là một nhóm con của $G$. Chứng minh công thức tổng Poisson
$$ \frac{1}{|H|} \sum_{x \in H} f(x) = \sum_{\chi = 1 \text{ trên } H} \hat f(\chi) , $$
và suy ra với $G = \mathbb{Z}/N\mathbb{Z}$ và $N = mn$ rằng
$$ \frac1n \sum_{j=0}^{n-1} f(mj) = \sum_{l=0}^{m-1} \hat f(ln) . $$
Công thức nào của Mục 9.3 là trường hợp $H = G$?
:::

::: exercise exr:fagr-orthogonality-again {level=3}
Chứng minh @thm:fagr-orthogonality theo cách thứ hai. Chứng tỏ rằng các giá trị của một đặc trưng $\chi \ne \chi_0$ là mọi căn bậc $m$ của đơn vị với một $m \ge 2$ nào đó, và mỗi giá trị được nhận với số lần như nhau. Sau đó dùng @thm:uni-sum-zero.
:::

::: exercise exr:fagr-inversion-again {level=3}
Chứng minh @thm:fagr-inversion mà không dùng việc các đặc trưng tạo thành một cơ sở. Trước hết chứng tỏ rằng $\sum_\chi \chi(x) = 0$ với $x \ne 0$, bằng một đặc trưng $\psi$ sao cho $\psi(x) \ne 1$. Sau đó thay định nghĩa của $\hat f(\chi)$ vào vế phải của @eq:fagr-inversion.
:::

::: exercise exr:fagr-radix-three {level=3}
Cho $N = 3m$. Tìm ba công thức giống @eq:fagr-step cho $A_k$, $A_{k+m}$ và $A_{k+2m}$ với $0 \le k < m$. Chứng minh rằng với $N = 3^n$, phương pháp này cần $\frac{2N}{3} \log_3 N$ phép nhân với các thừa số $\omega_N^{-sk}$ có $s = 1, 2$, nếu không đếm các tích với các căn bậc ba cố định của đơn vị.
:::

::: exercise exr:fagr-double-dual-again {level=3}
Chứng minh @thm:fagr-double-dual một cách trực tiếp với $G = \mathbb{Z}/N\mathbb{Z}$: liệt kê các đặc trưng của $\hat G$. Sau đó chứng tỏ rằng nếu định lý đúng với $G$ và với $H$, thì nó đúng với $G \times H$.
:::

::: exercise exr:fagr-cooley-tukey {level=4 source=cooley1965}
Cooley và Tukey đếm một phép toán cho mỗi tích có một phép cộng theo sau.

1. Với $N = r_1 r_2$, tính @eq:fagr-general-step với $p = r_1$ và $m = r_2$ bằng các tổng trực tiếp. Chứng tỏ rằng $N(r_1 + r_2)$ phép toán là đủ.
2. Chứng tỏ rằng $N(r_1 + \dots + r_n)$ phép toán là đủ với $N = r_1 \cdots r_n$.
3. Cho mọi $r_i$ bằng $r$. Chứng tỏ rằng số phép toán là $N \log_2 N \cdot \frac{r}{\log_2 r}$, và tìm số nguyên $r \ge 2$ làm cho nó nhỏ nhất. Lợi được bao nhiêu so với $r = 2$?
:::

::: exercise exr:fagr-dirichlet-four {level=4 source=dirichlet1837}
Theo chứng minh của Dirichlet với $q = 4$. Cho $\chi$ là đặc trưng modulo $4$ với $\chi(3) = -1$.

1. Chứng tỏ rằng $\frac23 \le L(s, \chi) \le 1$ với $s \ge 1$, và rằng $L(1, \chi) = \frac{\pi}{4}$.
2. Chứng tỏ rằng $L(s, \chi) = \prod_p \big( 1 - \chi(p) p^{-s} \big)^{-1}$ với $s > 1$. Suy ra rằng $\sum_p \chi(p) p^{-s}$ bị chặn khi $s \to 1$.
3. Kết luận rằng có vô hạn số nguyên tố $p \equiv 1$ và vô hạn số nguyên tố $p \equiv 3 \pmod 4$.
:::

::: exercise exr:fagr-compute {level=2 compute=true}
Viết biến đổi trực tiếp và biến đổi cơ số 2 tại chỗ. Với $N = 2^4, 2^6, \dots, 2^{16}$ và các số thực ngẫu nhiên $a_j$ trong $[-1, 1]$, in ra hai số phép nhân, hai thời gian, và hiệu lớn nhất giữa hai kết quả. Tổng trực tiếp tại $2^{16}$ cần $4.3 \cdot 10^9$ phép nhân, có thể mất vài phút, nên hãy bắt đầu với $N$ nhỏ hơn. Mỗi thời gian tăng bao nhiêu lần khi $N$ lớn gấp bốn?
:::

::: exercise exr:fagr-lean {level=2 lean=true}
`ZMod.dft` của Mathlib là tổng không có thừa số trên `ZMod N`. Phát biểu và chứng minh trong Lean rằng biến đổi của biến đổi của `Φ : ZMod N → ℂ` là $j \mapsto N \, \Phi(-j)$. Vì sao thừa số ở đây là $N$, trong khi nó là $\frac{1}{|G|}$ trong @eq:fagr-twice?
:::

## Cùng trao đổi

- Một sóng trên mặt đồng hồ tám giờ không thể quay nhanh hơn $\chi_4$. Hãy giải thích cho một bạn cùng lớp vì sao $\chi_7$ là một sóng chậm, và điều này liên quan thế nào tới những bánh xe dường như quay ngược trong phim.
- Biến đổi trên $G$ không cần tích phân và không cần giới hạn. Hãy thảo luận những bước nào của Chương 3 trở nên ngắn hơn với một nhóm hữu hạn.
- Dự án: ghi lại một giây của một âm nhạc, tính biến đổi nhanh của nó, và tìm các nốt từ các hệ số lớn nhất. Giải thích độ dài của bản ghi giới hạn độ chính xác của các tần số như thế nào.
