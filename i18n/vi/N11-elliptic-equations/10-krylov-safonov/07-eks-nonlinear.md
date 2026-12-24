---
title: "Phương trình phi tuyến hoàn toàn"
source: content/N11-elliptic-equations/10-krylov-safonov/07-eks-nonlinear.md
source_hash: "414fc2af"
translator: agent
reviewed_by: ""
---

## Vì sao các hệ số đo được quan trọng

Một ma trận $A(x)$ mà ta chỉ biết hai cận đến từ đâu? Thường là từ một phương trình phi tuyến có dữ liệu trơn. Khi đó ta chỉ biết $A$ qua nghiệm, và về nghiệm thì ta chưa biết gì.

Gọi $\mathcal{S}$ là không gian các ma trận đối xứng $n \times n$, và lấy $F \colon \mathcal{S} \to \mathbb{R}$. Phương trình
$$ F(D^2 u) = 0 $$ {#eq:eks-nonlinear}
là một **phương trình eliptic phi tuyến hoàn toàn** nếu $F$ không afin và $F$ tăng khi ta cộng một ma trận dương vào đối số, ít nhất là trên tập các ma trận được phép. Bản thân các đạo hàm cấp hai nằm bên trong một hàm phi tuyến. Trái lại, $-\Delta u = f(u)$ và phương trình mặt cực tiểu là tuyến tính theo các đạo hàm cấp hai. Với $F \in C^1(\mathcal{S})$, ta viết $F_{ij} = \frac{\partial F}{\partial N_{ij}}$, sao cho $dF(N) H = \sum_{i,j} F_{ij}(N) H_{ij}$ với $H$ đối xứng và $F_{ij} = F_{ji}$. Ta gọi $F$ là *eliptic đều* với các cận $a_0$ và $a_1$ nếu
$$ a_0 |\xi|^2 \le \sum_{i,j} F_{ij}(N) \, \xi_i \xi_j \le a_1 |\xi|^2 \qquad \text{với mọi } N \in \mathcal{S}, \ \xi \in \mathbb{R}^n . $$ {#eq:eks-f-elliptic}

::: example ex:eks-operators (Ba toán tử)
1. *Điều khiển.* Tại mỗi điểm, một người chơi chọn một trong các ma trận đối xứng $A_1, \dots, A_m$ có các giá trị riêng nằm giữa $a_0$ và $a_1$ để kết quả lớn nhất. Điều này dẫn tới toán tử Bellman $F(N) = \max_k A_k : N$. Toán tử này lồi, vì nó là giá trị lớn nhất của các hàm tuyến tính.
2. *Trường hợp cực đoan.* Toán tử Pucci là giá trị lớn nhất của $A : N$ trên mọi ma trận đối xứng có các giá trị riêng nằm giữa $a_0$ và $a_1$. Nó bằng $a_1$ lần tổng các giá trị riêng dương của $N$ cộng với $a_0$ lần tổng các giá trị riêng âm.
3. *Độ cong.* Phương trình Monge-Ampère $\det D^2 u = f$ với $f > 0$ cho trước độ cong của một đồ thị. Ở đây $F_{ij}$ là phần bù đại số của $N_{ij}$. Trong các $N$ với $\det N > 0$, ma trận các phần bù này chỉ dương khi $N > 0$, nên phương trình chỉ eliptic với các hàm lồi, và @eq:eks-f-elliptic không đúng nếu không có một cận của $D^2 u$.

Hai toán tử đầu không thuộc lớp $C^1$, vì hai ma trận có thể cho cùng một giá trị lớn nhất. Ước lượng dưới đây cũng đúng với chúng. Với $H$ đối xứng có các phần $H_+, H_- \ge 0$, $H = H_+ - H_-$ và $H_+ H_- = 0$, số $F(N + H) - F(N)$ nằm giữa $a_0 \operatorname{tr} H_+ - a_1 \operatorname{tr} H_-$ và $a_1 \operatorname{tr} H_+ - a_0 \operatorname{tr} H_-$. Vậy nó bằng $A : H$ với một ma trận $A$ có các cận $a_0$ và $a_1$, và ta chỉ dùng đến điều này.
:::

*Các hiệu.* Giả sử $u$ và $v$ thuộc lớp $C^2$ với $F(D^2 u) = F(D^2 v) = 0$. Theo định lý cơ bản của giải tích, $w = u - v$ thỏa mãn
$$ 0 = F(D^2 u) - F(D^2 v) = \sum_{i,j} a_{ij}(x) \, \partial_{ij} w , \qquad a_{ij}(x) = \int_0^1 F_{ij} \big( D^2 v + \tau (D^2 u - D^2 v) \big) \, d\tau . $$ {#eq:eks-difference}
Ma trận $(a_{ij}(x))$ có các cận $a_0$ và $a_1$. Ở đây nó liên tục, nhưng môđun liên tục của nó phụ thuộc vào $D^2 u$ và $D^2 v$, mà về chúng ta không có ước lượng nào. Vì thế @thm:eks-solvability và Chương 6 không cho cận đều, còn định lý Krylov-Safonov thì có. Với $v(x) = u(x + he)$, ta được thông tin về một nghiệm.

::: proposition prop:eks-c1-estimate (Ước lượng trong $C^{1,\gamma}$)
Giả sử $F \in C^1(\mathcal{S})$ thỏa mãn @eq:eks-f-elliptic, và $u \in C^2(B_1)$ bị chặn với $F(D^2 u) = 0$ trong $B_1$. Khi đó
$$ \sup_{B_{1/2}} |\nabla u| + \sup_{x \ne y \in B_{1/2}} \frac{|\nabla u(x) - \nabla u(y)|}{|x - y|^\gamma} \le C \, \sup_{B_1} |u| $$ {#eq:eks-c1-estimate}
với các hằng số phổ dụng $\gamma \in (0, 1)$ và $C$.
:::

Số mũ này là số mũ của @thm:eks-holder. Chứng minh áp dụng định lý đó cho các tỉ sai phân $\frac1h (u(x + he) - u(x))$, là nghiệm của @eq:eks-difference. Sau đó cho $h \to 0$, ta được một cận của chuẩn Hölder của $\nabla u$ theo cận trên đúng của $|\nabla u|$ trên một hình cầu lớn hơn. Phép nội suy và @lem:esc-absorb khử cận trên đúng này. Các bước là @exr:eks-c1-proof. Cận này không chứa độ lớn của $D^2 u$, mặc dù ta đã giả sử $D^2 u$ liên tục.

## Các đạo hàm cấp hai

Ta có thể lặp lại cách làm này cho $\nabla u$ để đi tới $D^2 u$ không? Nếu $F$ trơn và $u$ có ba đạo hàm, thì $w = \partial_k u$ thỏa mãn $\sum F_{ij}(D^2 u) \, \partial_{ij} w = 0$. Điều này lại chỉ cho một ước lượng của $\nabla u$. Với $\partial_{kk} u$ ta lấy đạo hàm hai lần:
$$ \sum_{i,j} F_{ij} \, \partial_{ij} (\partial_{kk} u) = - \sum_{i,j,r,s} F_{ij,rs} \, \partial_{ijk} u \, \partial_{rsk} u . $$ {#eq:eks-second}
Vế phải chứa các đạo hàm cấp ba mà ta không kiểm soát được. Nhưng nếu $F$ lõm, thì vế phải không âm, và nếu $F$ lồi, thì vế phải không dương. Vậy mỗi $\partial_{kk} u$, và mỗi đạo hàm cấp hai theo một hướng, là một nghiệm dưới hoặc một nghiệm trên của một phương trình với các cận $a_0$ và $a_1$. Đó chính là loại hàm mà @thm:eks-weak-harnack nói đến.

Evans và Krylov dùng điều này năm 1982. Định lý của họ nói rằng: nếu $F$ lồi hoặc lõm với các cận @eq:eks-f-elliptic, thì một nghiệm $u \in C^2(B_1)$ thỏa mãn
$$ \sup_{B_{1/2}} |D^2 u| + \sup_{x \ne y \in B_{1/2}} \frac{|D^2 u(x) - D^2 u(y)|}{|x - y|^\gamma} \le C \big( \sup_{B_1} |u| + |F(0)| \big) , $$ {#eq:eks-evans-krylov}
trong đó $\gamma$ và $C$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$ [@evans1982; @krylov1983]. Với ước lượng này, và với các xấp xỉ trơn của $F$, phương pháp liên tục cho các nghiệm của phương trình Bellman thuộc lớp $C^{2,\gamma}$ bên trong miền. N32 chứng minh định lý này. Trong cuốn này, ta không dùng nó ở đâu cả.

Nếu không có tính lồi, câu trả lời phụ thuộc vào số chiều. Với $n = 2$, ước lượng của $D^2 u$ đúng với mọi $F$ thỏa mãn @eq:eks-f-elliptic, như công trình năm 1953 của Nirenberg cho thấy [@nirenberg1953b]. Với $n = 5$ thì nó sai. Nadirashvili và Vlăduţ tìm được, với mỗi $\delta \in [0, 1)$, một hàm $F$ eliptic đều trên các ma trận $5 \times 5$ và một nghiệm của $F(D^2 u) = 0$ thuần nhất bậc $2 - \delta$ và giải tích bên ngoài $0$ [@nadirashvilivladut2013]. Với $\delta > 0$, các đạo hàm cấp hai của nghiệm này không bị chặn ở gần $0$. Thêm các biến mà $u$ không phụ thuộc vào, ta được các ví dụ trong mọi số chiều $n \ge 5$. Với $n = 4$, một bản thảo tháng 12 năm 2026 thông báo các nghiệm trong $\mathbb{R}^4$ với một $F$ trơn mà không khả vi hai lần tại $0$ [@kim2026]. Bản thảo này chưa được phản biện. Với $n = 3$, câu hỏi vẫn còn mở, theo hiểu biết của chúng tôi vào lúc viết.

Một hàm $u$ như vậy không thuộc lớp $C^2$, thế thì nói nó là một nghiệm có nghĩa là gì? Nhân @eq:eks-nonlinear với một hàm thử rồi lấy tích phân không giúp được gì. Người ta kiểm tra bằng các hàm: nếu một hàm trơn chạm vào $u$ từ phía trên tại một điểm, thì $F$ của ma trận Hesse của hàm đó phải $\ge 0$ tại điểm ấy, và nếu nó chạm từ phía dưới thì giá trị này phải $\le 0$. Đó là một *nghiệm nhớt*, và N17 nghiên cứu khái niệm này. Tập tiếp xúc của @sec:eks-abp đã chứa ý tưởng này, với các mặt phẳng thay cho các hàm trơn.

::: check chk:eks-nonlinear
1. Hàm nào sau đây là eliptic đều trên toàn bộ $\mathcal{S}$: $F(N) = \operatorname{tr} N$, $F(N) = \operatorname{tr} N + \frac12 \sin(\operatorname{tr} N)$, $F(N) = \det N$?
2. Tính toán tử Pucci tại ma trận đường chéo có các phần tử $3$ và $-1$ với $a_0 = 1$ và $a_1 = 5$.
3. Giả sử $F$ thỏa mãn @eq:eks-f-elliptic, và $u, v \in C^2(U) \cap C(\bar U)$ thỏa mãn $F(D^2 u) = F(D^2 v)$ trong một tập $U$ bị chặn, với $u = v$ trên $\partial U$. Chứng tỏ rằng $u = v$.
:::
