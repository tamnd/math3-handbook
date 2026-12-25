---
title: "Đối đồng điều Galois"
source: content/A10-homological-algebra/06-group-cohomology/08-grco-galois.md
source_hash: "98550b88"
translator: agent
reviewed_by: ""
---

## Các môđun từ một trường {#sec:grco-link-galois link=A5}

*Nhắc lại từ A5.* Một mở rộng Galois hữu hạn $L/k$ có một nhóm $G = \operatorname{Gal}(L/k)$ gồm $[L : k]$ tự đẳng cấu với $L^G = k$ (@thm:ftgt-galois-equiv). Các phần tử khác nhau của $G$ độc lập tuyến tính trên $L$ như các hàm trên $L^\times$, theo định lý Dedekind (@thm:ftgt-dedekind). Chuẩn và vết của $x \in L$ là tích và tổng của mọi $\sigma(x)$ (@prop:kumm-norm-product). Nhóm Galois của một mở rộng Galois vô hạn là profinite (@thm:igal-galois-limit).

*Đại số đồng điều thêm vào điều gì.* Các nhóm $L$ và $L^\times$ là các $G$-môđun, với các nhóm bất biến $k$ và $k^\times$. Vậy mỗi dãy khớp các môđun như vậy có một dãy khớp dài trên $k$. Đối đồng điều của một nhóm Galois với giá trị trong một môđun rời rạc được gọi là **đối đồng điều Galois**. Nó có hai định lý triệt tiêu, và chúng là nền tảng của nó.

::: theorem thm:grco-hilbert-90 (Định lý 90 của Hilbert, ở dạng của Noether)
Cho $L/k$ là một mở rộng Galois hữu hạn có nhóm $G$. Khi đó $H^1(G, L^\times) = 0$.
:::

::: proof
Viết $L^\times$ theo lối nhân, và cho $f$ là một đồng cấu chéo, nên $f(\sigma\tau) = f(\sigma) \, \sigma(f(\tau))$. Theo định lý Dedekind, hàm $\sum_{\tau} f(\tau)\tau$ trên $L^\times$ không bằng $0$. Vậy có $c \in L^\times$ với $b = \sum_{\tau \in G} f(\tau) \, \tau(c) \neq 0$. Khi đó
$$ \sigma(b) = \sum_{\tau} \sigma(f(\tau)) \, \sigma\tau(c) = f(\sigma)^{-1} \sum_{\tau} f(\sigma\tau) \, \sigma\tau(c) = f(\sigma)^{-1} b . $$
Vậy $f(\sigma) = b/\sigma(b) = \sigma(b^{-1})/b^{-1}$, và $f$ là chính.
:::

::: lean thm:grco-hilbert-90
:::

Nếu $G$ là cyclic với phần tử sinh $\sigma$, thì @thm:grco-cyclic biến định lý thành phát biểu sau: một phần tử có chuẩn $1$ có dạng $\sigma(c)/c$. Đây là dạng của Hilbert (@thm:kumm-hilbert90). Chứng minh là giá trị trung bình của các mục trước, với các số $\tau(c)$ làm trọng số. Đặc số của $k$ có thể chia hết $\lvert G \rvert$, nên các trọng số bằng nhau sẽ không dùng được.

::: theorem thm:grco-additive (Nhóm cộng của một trường) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $L/k$ là một mở rộng Galois hữu hạn có nhóm $G$. Khi đó $H^n(G, L) = 0$ với mọi $n \geq 1$.
:::

::: proof
Theo định lý Dedekind, vết $\sum_\sigma \sigma$ không phải là hàm không trên $L$. Các giá trị của nó nằm trong $k$, và nó là $k$-tuyến tính, nên có $\theta \in L$ có vết $1$. Cho $f$ là một đối chu trình bậc $n \geq 1$, và đặt
$$ b(g_1, \dots, g_{n-1}) = \sum_{h \in G} f(g_1, \dots, g_{n-1}, h) \cdot (g_1 \cdots g_{n-1}h)(\theta) . $$
Ta lặp lại chứng minh của @lem:grco-average. Nhân $(df)(g_1, \dots, g_n, h) = 0$ với $w_h = (g_1 \cdots g_nh)(\theta)$ và lấy tổng trên $h$. Số hạng đầu cho $g_1b(g_2, \dots, g_n)$, vì $w_h = g_1((g_2 \cdots g_nh)(\theta))$. Trong các số hạng ở giữa, $w_h$ là trọng số thuộc về $b(\dots, g_ig_{i+1}, \dots)$. Trong số hạng có $g_nh$, nó là trọng số cho số hạng ứng với $g_nh$ của $b(g_1, \dots, g_{n-1})$. Số hạng cuối là $(-1)^{n+1}f(g_1, \dots, g_n) \sum_h w_h$, và tổng này là vết của $\theta$, tức là $1$. Vậy $db = (-1)^nf$.
:::

## Hai lý thuyết cổ điển trong hai dòng

Cho $k_s$ là một bao đóng tách được của $k$, tức là hợp của các mở rộng Galois hữu hạn của $k$ bên trong một bao đóng đại số. Cho $G_k = \operatorname{Gal}(k_s/k)$. Với một nhóm con chuẩn tắc mở $U$, trường $L = k_s^U$ là một mở rộng Galois hữu hạn có nhóm $G_k/U$. Mỗi phần tử của $k_s$ nằm trong một trường như vậy, nên $k_s$ và $k_s^\times$ là các môđun rời rạc. Vậy theo @thm:grco-profinite
$$ H^1(G_k, k_s^\times) = 0 , \qquad H^n(G_k, k_s) = 0 \quad (n \geq 1) . $$ {#eq:grco-separable}

::: corollary cor:grco-kummer (Kummer và Artin-Schreier) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
1. Cho $n$ là một số nguyên dương khác $0$ trong $k$, và cho $\mu_n \subset k_s^\times$ là nhóm các căn bậc $n$ của đơn vị. Khi đó $H^1(G_k, \mu_n) \cong k^\times/(k^\times)^n$. Nếu $\mu_n \subset k$, đây là một đẳng cấu $k^\times/(k^\times)^n \cong \operatorname{Hom}_c(G_k, \mu_n)$, gửi $a$ đến $\sigma \mapsto \sigma(\sqrt[n]{a})/\sqrt[n]{a}$.
2. Cho $k$ có đặc số $p > 0$, và cho $\wp(x) = x^p - x$. Khi đó $k/\wp(k) \cong \operatorname{Hom}_c(G_k, \mathbb{F}_p)$, và $H^n(G_k, \mathbb{F}_p) = 0$ với $n \geq 2$.
:::

::: proof
Với phần 1, $x^n - a$ tách được khi $a \neq 0$, nên $1 \to \mu_n \to k_s^\times \xrightarrow{n} k_s^\times \to 1$ là khớp. Dãy khớp dài của nó bắt đầu bằng $k^\times \xrightarrow{n} k^\times \to H^1(G_k, \mu_n) \to H^1(G_k, k_s^\times) = 0$. Đồng cấu nối nâng $a$ lên $\sqrt[n]{a}$ và lấy $d$ của nó.

Với phần 2, $x^p - x - a$ có đạo hàm $-1$, nên nó tách được, và $0 \to \mathbb{F}_p \to k_s \xrightarrow{\wp} k_s \to 0$ là khớp. Các nhóm $H^n(G_k, k_s)$ bằng $0$ với $n \geq 1$. Vậy dãy này cho $k \xrightarrow{\wp} k \to H^1(G_k, \mathbb{F}_p) \to 0$, và $0$ ở trên bậc $1$.
:::

Một đồng cấu liên tục từ $G_k$ lên một nhóm cyclic cấp $n$ có hạt nhân mở, và trường cố định của hạt nhân là một mở rộng cyclic bậc $n$. Vậy phần 1 liệt kê các mở rộng cyclic của $k$ khi $k$ chứa các căn của đơn vị, và phần 2 liệt kê các mở rộng cyclic bậc $p$ trong đặc số $p$. A5 chứng minh kết quả thứ nhất trong đặc số $0$ (@thm:kumm-cyclic) và kết quả thứ hai cho từng trường một (@prop:kumm-artin-schreier). Ở đây hai định lý triệt tiêu làm mọi việc.

::: example ex:grco-quadratic (Mở rộng bậc hai)
Với $n = 2$ và một trường có đặc số khác $2$, ta có $\mu_2 = \{1, -1\} \subset k$. Vậy các mở rộng bậc hai của $k$ tương ứng với các phần tử $\neq 1$ của $k^\times/(k^\times)^2$, qua $a \mapsto k(\sqrt a)$. Với $k = \mathbb{F}_q$ có $q$ lẻ thì có một mở rộng. Với $k = \mathbb{Q}$, nhóm này có cơ sở gồm $-1$ và mọi số nguyên tố, trên $\mathbb{F}_2$. Với $k = \mathbb{F}_2$, phần 2 thay thế: $\wp = 0$ trên $\mathbb{F}_2$, nên $k/\wp(k)$ có hai phần tử, và có một mở rộng bậc hai.
:::

::: check chk:grco-galois
1. Cho $L = \mathbb{Q}(i)$. Tìm $c \in L$ với $\sigma(c)/c = (3 + 4i)/5$, trong đó $\sigma$ là phép liên hợp phức.
2. Cho $\mu \subset L^\times$ là nhóm mọi căn của đơn vị trong $L$. Bước nào trong chứng minh của @thm:grco-hilbert-90 không còn đúng với $\mu$ thay cho $L^\times$?
3. Vì sao $H^n(G_k, \mathbb{F}_p) = 0$ với $n \geq 1$ khi $k$ là một trường đóng tách được, và cả khi $k = \mathbb{R}$ và $p$ lẻ?
:::
