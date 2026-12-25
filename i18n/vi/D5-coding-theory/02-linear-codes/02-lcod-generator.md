---
title: "Ma trận sinh"
source: content/D5-coding-theory/02-linear-codes/02-lcod-generator.md
source_hash: "7356d5b3"
translator: agent
reviewed_by: ""
---

Ta biết một không gian con khi biết một cơ sở của nó. Ta viết các vectơ cơ sở thành các hàng của một ma trận.

::: definition def:lcod-generator (Ma trận sinh)
Một **ma trận sinh** của một mã $[n, k]_q$ $C$ với $k \ge 1$ là một ma trận $G$ cỡ $k \times n$ trên $\mathbb{F}_q$ có các hàng tạo thành một cơ sở của $C$.
:::

::: lean def:lcod-generator
:::

Vậy $C$ là [[row-space|không gian hàng]] của $G$ (@def:row-space), và $G$ có hạng $k$. Một thông điệp là một hàng $m \in \mathbb{F}_q^k$, và bộ mã hóa tính $mG$, tổ hợp của các hàng với các hệ số $m_1, \dots, m_k$. Ánh xạ này là một song ánh tuyến tính từ $\mathbb{F}_q^k$ đến $C$, vì các hàng là một cơ sở.

Một mã nhị phân $[400, 200]$ có $2^{200}$ từ mã, nhưng ma trận sinh của nó có $200 \cdot 400 = 80\,000$ bit, tức là 10 kilobyte. Để mã hóa một thông điệp, ta cộng nhiều nhất 200 hàng.

::: example ex:lcod-hamming-generator (Một ma trận sinh của mã Hamming)
@alg:hamming đặt các bit dữ liệu vào các vị trí 3, 5, 6 và 7. Nó mã hóa các thông điệp 1000, 0100, 0010 và 0001 thành các hàng $1110000$, $1001100$, $0101010$ và $1101001$ của một ma trận $G$. Các cột 3, 5, 6 và 7 chứa ma trận đơn vị, nên các hàng độc lập và sinh ra mã có số chiều 4. Thông điệp $1011$ cho $1110000 + 0101010 + 1101001 = 0110011$, như trong @fig:lcod-opening và @ex:hamming-run.
:::

## Dạng hệ thống

Một mã có nhiều ma trận sinh, mỗi cơ sở có thứ tự cho một ma trận. Các phép biến đổi hàng làm đổi cơ sở mà không làm đổi mã.

::: theorem thm:lcod-systematic (Dạng hệ thống) {lean="none: chứng minh cần một hoán vị các vị trí để đưa một tập thông tin lên đầu; phần tính với ma trận khối dài"}
Cho $C$ là một mã $[n, k]_q$ với $k \ge 1$. Sau một hoán vị thích hợp của $n$ vị trí, $C$ có một ma trận sinh dạng $[\, I_k \mid A \,]$ với một ma trận $A$ cỡ $k \times (n - k)$.
:::

::: proof
Cho $G_0$ là một ma trận sinh của $C$. Các phép biến đổi hàng đưa nó về [[reduced-echelon-form|dạng bậc thang rút gọn]] (@thm:rref-exists), và các hàng của kết quả vẫn tạo thành một cơ sở của $C$. Hạng là $k$, nên có $k$ phần tử trụ, và các cột trụ là các cột của $I_k$ theo thứ tự. Chuyển các cột trụ lên đầu, và giữ nguyên thứ tự của các cột khác. Bây giờ ma trận là $[\, I_k \mid A \,]$, và nó sinh ra mã đã hoán vị.
:::

Một ma trận sinh $[\, I_k \mid A \,]$ được gọi là ở dạng hệ thống. Từ mã là $mG = (m, mA)$. Thông điệp nằm ở $k$ vị trí đầu tiên, và $n - k$ vị trí còn lại chứa các ký hiệu kiểm tra.

::: algorithm alg:lcod-systematic (Dạng hệ thống trên $\mathbb{F}_q$)
Đầu vào: một ma trận $G$ cỡ $k \times n$ trên $\mathbb{F}_q$ có hạng $k$. Đầu ra: $[\, I_k \mid A \,]$ và hoán vị $\pi$ của các cột, trong đó $\pi(j)$ là chỗ cũ của cột mới $j$. Lúc bắt đầu, $\pi$ là hoán vị đồng nhất.

1. với $i = 1, \dots, k$
2. | tìm cột đầu tiên $j \ge i$ có một phần tử khác không ở một hàng $r \ge i$
3. | đổi chỗ các hàng $i$ và $r$, đổi chỗ các cột $i$ và $j$, và ghi lại phép đổi chỗ vào $\pi$
4. | nhân hàng $i$ với nghịch đảo của phần tử của nó ở cột $i$
5. | với mỗi hàng $t \ne i$, trừ khỏi hàng $t$ bội của hàng $i$ làm cho phần tử của nó ở cột $i$ bằng không
6. trả về ma trận và $\pi$
:::

Bước 2 luôn tìm được một cột khi hạng là $k$. Hàm `Systematic` trong `examples/D5/linear` thực hiện các bước này theo môđun một số nguyên tố $p$.

::: example ex:lcod-systematic (Một mã cần một phép đổi chỗ)
Lấy các cột của ma trận trong @ex:lcod-hamming-generator theo thứ tự 1, 3, 5, 7, 2, 4, 6. Ma trận mới là ma trận đầu tiên trong @fig:lcod-systematic. Ba lượt đầu tiên làm sạch các cột 1, 2 và 3. Khi đó hàng 4 bằng không ở cột 4, nên thuật toán đổi chỗ các cột 4 và 5. Sau lượt cuối, $A$ có các hàng 101, 110, 111 và 011.
:::

::: figure fig:lcod-systematic {fig=d5-lcod-systematic width=1}
@alg:lcod-systematic trên một ma trận nhị phân cỡ $4 \times 7$. Các cột tô màu đã xong. Sau ba lượt, các cột 4 và 5 (khung đậm) đổi chỗ cho nhau.
:::

## Tập thông tin

Với một tập $I$ các vị trí, gọi $G_I$ là ma trận gồm các cột của $G$ có chỉ số trong $I$.

::: definition def:lcod-information-set (Tập thông tin)
Cho $C$ là một mã $[n, k]_q$ có ma trận sinh $G$. Một tập $I$ gồm $k$ vị trí là một **tập thông tin** của $C$ khi $G_I$ khả nghịch.
:::

::: lean def:lcod-information-set
:::

Việc chọn $G$ không ảnh hưởng gì, vì mọi ma trận sinh khác là $BG$ với $B$ khả nghịch, và $(BG)_I = B G_I$. Khi $I$ là một tập thông tin, các chữ cái của một từ mã tại $I$ xác định từ mã đó: từ $c_I = m G_I$ ta được $m = c_I G_I^{-1}$ và $c = mG$. Vậy mỗi cách chọn $k$ chữ cái tại $I$ ứng với đúng một từ mã. Khi $G_I$ suy biến, có $m \ne 0$ với $m G_I = 0$, và từ mã khác không $mG$ bằng không trên toàn bộ $I$.

::: example ex:lcod-information-sets (Các tập thông tin của mã Hamming)
Các vị trí 3, 5, 6, 7 của các bit dữ liệu tạo thành một tập thông tin. Các vị trí 1, 3, 5, 7 thì không: từ mã $0101010$ bằng không ở đó. Trong 35 tập gồm bốn vị trí, 28 tập là tập thông tin. Bảy tập còn lại là các tập mà trên đó một từ mã trọng số 3 bằng không.
:::

Theo @thm:lcod-systematic, mọi mã với $k \ge 1$ có một tập thông tin.

## Các mã tương đương

::: definition def:lcod-equivalent (Các mã tương đương)
Hai mã tuyến tính $C$ và $C'$ độ dài $n$ trên $\mathbb{F}_q$ là **các mã tương đương** khi $C'$ là tập các từ $(a_1 c_{\pi(1)}, \dots, a_n c_{\pi(n)})$ với $c \in C$. Ở đây $\pi$ là một hoán vị cố định của $\{1, \dots, n\}$, và $a_1, \dots, a_n \in \mathbb{F}_q$ cố định và khác không.
:::

::: lean def:lcod-equivalent
:::

Với $q = 2$, các vô hướng đều bằng 1, nên sự tương đương là một hoán vị của các vị trí. Các mã tương đương có cùng $n$, $k$ và $d$, và có cùng số từ mã với mỗi trọng số.

::: definition def:lcod-automorphism (Nhóm tự đẳng cấu)
**Nhóm tự đẳng cấu của mã** $C$ trên $\mathbb{F}_2$ có độ dài $n$ là nhóm $\operatorname{Aut}(C)$ gồm các hoán vị của $n$ vị trí đưa $C$ lên chính nó.
:::

::: lean def:lcod-automorphism
:::

Để kiểm tra một hoán vị, chỉ cần xét các hàng của $G$, vì ảnh của $C$ được sinh ra bởi các hàng đã hoán vị và có cùng kích thước với $C$.

::: algorithm alg:lcod-automorphisms (Tìm các tự đẳng cấu bằng tìm kiếm)
Đầu vào: một ma trận sinh $G$ và một ma trận kiểm tra chẵn lẻ $H$ của một mã nhị phân độ dài $n$.

1. với mỗi hoán vị $\pi$ của $n$ vị trí
2. | với mỗi hàng $g$ của $G$, gọi $g'$ là $g$ với các phần tử được chuyển chỗ theo $\pi$
3. | nếu $H g'^{\mathsf T} = 0$ với mọi hàng, xuất ra $\pi$
:::

::: lean alg:lcod-automorphisms
:::

Ma trận $H$ kiểm tra một từ có thuộc $C$ hay không, như @sec:lcod-parity giải thích.

::: example ex:lcod-aut-hamming (Các đối xứng của mã Hamming)
Với mã [7,4], chương trình thử $7! = 5040$ hoán vị và tìm được 168 tự đẳng cấu. Nhóm các hoán vị tác động lên tập các mã độ dài 7, và các mã tương đương với mã Hamming là quỹ đạo của mã này. [[stabilizer|Nhóm con ổn định]] của mã là nhóm tự đẳng cấu của nó. Vậy theo @thm:act-orbit-stabilizer có $5040/168 = 30$ mã khác nhau độ dài 7 tương đương với nó. @ex:lcod-gl3 giải thích số 168.
:::

::: check chk:lcod-generator
1. Tìm một ma trận sinh ở dạng hệ thống của mã trọng số chẵn độ dài 4.
2. Những tập nào gồm hai vị trí là tập thông tin của mã $\{0000, 1100, 0011, 1111\}$?
3. Các mã $\{000, 110\}$ và $\{000, 011\}$ có tương đương không? Còn $\{000, 110\}$ và $\{000, 111\}$ thì sao?
:::
