---
title: Lanczos trong dấu phẩy động
source: content/C3-numerical-linear-algebra/10-arnoldi-lanczos/06-arn-finite.md
source_hash: "5ecaf8c0"
translator: agent
reviewed_by: ""
---

Hệ thức truy hồi ba số hạng chỉ trực giao hóa mỗi vectơ mới với hai vectơ, còn các vectơ khác trực giao với nó trong số học chính xác. Trong dấu phẩy động điều này không còn đúng. Luận án của Paige [@paige1971] đã chỉ ra rằng sự mất tính trực giao theo một quy luật chính xác, và rằng phương pháp vẫn hữu ích. Trong suốt mục này $\varepsilon_{\mathrm{mach}} = 2^{-52}$ là epsilon máy.

## Sự mất tính trực giao

@fig:arn-orthogonality chạy Lanczos thuần trên $A = \operatorname{diag}(1, \dots, 100)$ từ vectơ toàn số một. Độ mất trực giao $\max_{i \le k} \lvert v_i^{\mathsf T} v_{k + 1} \rvert$ bắt đầu gần $10^{-16}$, vượt $10^{-8}$ tại $k = 62$ và vượt $10^{-2}$ tại $k = 78$. Với trực giao hóa lại đầy đủ, nó luôn dưới $10^{-15}$. Sự mất này không phải là một sự trôi chậm của các sai số làm tròn. Nó bắt đầu khi giá trị Ritz lớn nhất đã hội tụ, và nó hướng theo vectơ Ritz của giá trị đó.

::: figure fig:arn-orthogonality {fig=c3-arn-orthogonality width=0.85}
Lanczos thuần trong dấu phẩy động với $A = \operatorname{diag}(1, \dots, 100)$ từ vectơ toàn số một, $k = 10, \dots, 80$, trên thang lôgarit. Phần dư $\beta_k \lvert s_{k1} \rvert$ của cặp Ritz lớn nhất $(\theta_1, y_1)$ giảm, và thành phần $\lvert y_1^{\mathsf T} v_{k + 1} \rvert$ tăng như ảnh gương của nó, với độ mất trực giao bám sát phía sau (nét đứt). Đường nét đứt nằm ngang là độ mất trực giao khi trực giao hóa lại đầy đủ.
:::

## Định lý của Paige

Paige đã phân tích các đại lượng được tính. Hằng số $c$ dưới đây tăng chậm theo $n$ và $k$, và ta bỏ qua các số hạng cấp $\varepsilon_{\mathrm{mach}}^{2}$.

::: theorem thm:arn-paige (Paige) {lean="none: một phát biểu về sai số làm tròn trong dấu phẩy động với một hằng số c không xác định, và cuốn sách không có mô hình dấu phẩy động trong Lean"}
Cho quá trình Lanczos của @def:arn-lanczos chạy $k$ bước trong dấu phẩy động, và cho $\alpha_j$, $\beta_j$, $v_j$ và $T_k$ là các số, các vectơ và ma trận được tính. Khi đó

1. $A V_k = V_k T_k + \beta_k v_{k + 1} e_k^{\mathsf T} + F_k$ với $\lVert F_k \rVert \le c \, \varepsilon_{\mathrm{mach}} \lVert A \rVert$;
2. $\bigl\lvert \lVert v_j \rVert - 1 \bigr\rvert \le c \, \varepsilon_{\mathrm{mach}}$ và $\beta_j \lvert v_j^{\mathsf T} v_{j + 1} \rvert \le c \, \varepsilon_{\mathrm{mach}} \lVert A \rVert$ với mỗi $j \le k$;
3. nếu $T_k s_i = \theta_i s_i$ với $\lVert s_i \rVert = 1$, $s_{ki} = e_k^{\mathsf T} s_i$ và $y_i = V_k s_i$, thì
$$ \beta_k \, s_{ki} \; y_i^{\mathsf T} v_{k + 1} = -\gamma_{ii} , \qquad \lvert \gamma_{ii} \rvert \le c \, \varepsilon_{\mathrm{mach}} \lVert A \rVert . $$ {#eq:arn-paige}
:::

Phần 1 và 2 đến từ một phân tích sai số làm tròn của mỗi bước, theo kiểu của Chương 2. Phần 2 là tính trực giao cục bộ: mỗi vectơ trực giao với vectơ ngay trước nó, sai khác một lượng làm tròn. Ta chứng minh đồng nhất thức đằng sau phần 3 từ phần 1 và 2.

::: proof
Viết $T = T_k$, $V = V_k$, và $V^{\mathsf T} V = I + E + R + R^{\mathsf T}$, với $E$ là ma trận đường chéo và $R$ là ma trận tam giác trên ngặt. Nhân bên trái phần 1 với $V^{\mathsf T}$. Ma trận $V^{\mathsf T} A V$ đối xứng, nên nó bằng chuyển vị của nó, và
$$ T V^{\mathsf T} V - V^{\mathsf T} V T = \beta_k \bigl( V^{\mathsf T} v_{k + 1} e_k^{\mathsf T} - e_k v_{k + 1}^{\mathsf T} V \bigr) + V^{\mathsf T} F_k - F_k^{\mathsf T} V . $$
Cho $X = T R - R T$. Theo @exr:arn-paige-identity, $X$ là ma trận tam giác trên và $T R^{\mathsf T} - R^{\mathsf T} T = -X^{\mathsf T}$. Số hạng thứ nhất ở vế phải là tam giác trên và số hạng thứ hai là tam giác dưới. Vậy các phần tam giác trên ngặt của hai vế cho
$$ X = \beta_k V^{\mathsf T} v_{k + 1} e_k^{\mathsf T} + G , $$
với $G$ là ma trận tam giác trên. Các phần tử của $G$ đến từ $F_k$, $E$ và các số $\beta_j v_j^{\mathsf T} v_{j + 1}$, và Paige cũng chỉ ra rằng các phần tử của $T$ nhiều nhất bằng một bội vừa phải của $\lVert A \rVert$. Vậy theo phần 1 và 2, mọi phần tử của $G$ nhiều nhất bằng một bội của $\varepsilon_{\mathrm{mach}} \lVert A \rVert$.

Theo @exr:arn-paige-identity, $s_i^{\mathsf T} X s_i = 0$. Nhân phương trình của $X$ với $s_i^{\mathsf T}$ bên trái và với $s_i$ bên phải. Điều này cho $0 = \beta_k (y_i^{\mathsf T} v_{k + 1}) s_{ki} + s_i^{\mathsf T} G s_i$, tức là @eq:arn-paige với $\gamma_{ii} = s_i^{\mathsf T} G s_i$.
:::

Theo @prop:arn-residual, $\beta_k \lvert s_{ki} \rvert$ là phần dư của cặp Ritz $(\theta_i, y_i)$, sai khác một lượng làm tròn. Vậy @eq:arn-paige nói rằng phần dư nhân với thành phần của $v_{k + 1}$ theo $y_i$ có cấp $\varepsilon_{\mathrm{mach}} \lVert A \rVert$. Vậy vectơ mới có thêm một thành phần theo một vectơ Ritz ngay khi phần dư của nó trở nên nhỏ. Trong @fig:arn-orthogonality, tích này nằm giữa $10^{-16}$ và $6 \cdot 10^{-16}$ với mọi $k$, dưới $\varepsilon_{\mathrm{mach}} \lVert A \rVert = 2.2 \cdot 10^{-14}$. Sự mất tính trực giao đi cùng sự hội tụ.

## Trị riêng ma

Khi $v_{k + 1}$ có một thành phần lớn theo một vectơ Ritz đã hội tụ $y_1 \approx u_1$, quá trình chạy như thể nó có một vectơ ban đầu mới với một thành phần theo $u_1$, và nó tìm lại $\lambda_1$. Một giá trị Ritz hội tụ về một trị riêng mà một giá trị Ritz trước đó đã hội tụ về là một **trị riêng ma**. Trong số học chính xác nó không thể xảy ra. Không gian $\mathcal{K}_k$ chỉ chứa một hướng của mỗi không gian riêng, và theo tính đan xen, giá trị Ritz thứ $i$ nhiều nhất bằng trị riêng phân biệt thứ $i$ mà $v_1$ thấy, nên $\theta_2$ luôn dưới $\lambda_2$.

@fig:arn-ghosts cho thấy các trị riêng ma của ma trận đường chéo Strakoš cấp 30, với các phần tử
$$ \lambda_i = 0.1 + \frac{i - 1}{29} (100 - 0.1) \, 0.9^{30 - i} , \qquad i = 1, \dots, 30 . $$
Các trị riêng của nó dày đặc gần 0.1 và cách xa nhau gần 100. Trong số học chính xác, quá trình dừng tại $k = 30$ với $\beta_{30} = 0$. Trong dấu phẩy động, $\beta_{30}$ khác không và quá trình tiếp tục. Tại $k = 30$ có hai giá trị Ritz nằm cách 100 không quá $10^{-8}$, tại $k = 50$ có ba, tại $k = 60$ có bốn và tại $k = 80$ có năm.

::: figure fig:arn-ghosts {fig=c3-arn-ghosts width=0.85}
Các giá trị Ritz trên 60 của Lanczos thuần trong dấu phẩy động với ma trận đường chéo Strakoš với $n = 30$ từ vectơ toàn số một, với $k = 1, \dots, 80$. Các đường là các trị riêng 65.39, 75.44, 86.91 và 100. Các bản sao của mỗi trị riêng đã hội tụ lần lượt xuất hiện. Tại $k = 80$, bốn trị riêng lớn nhất có 4, 4, 5 và 5 bản sao trong khoảng cách $10^{-8}$, ghi ở bên phải.
:::

Các trị riêng ma không làm các trị riêng bị sai. Paige [@paige1980] đã chứng minh rằng một giá trị Ritz với $\beta_k \lvert s_{ki} \rvert$ nhỏ nằm gần một trị riêng của $A$, ngay cả sau khi mất tính trực giao. Greenbaum đã chỉ ra rằng các $T_k$ được tính là các ma trận của Lanczos chính xác cho một ma trận lớn hơn có các trị riêng nằm trong các khoảng nhỏ quanh các trị riêng của $A$ [@greenbaum1997]. Nhưng các trị riêng ma làm phí các bước, và chúng che giấu bội: chỉ từ các giá trị Ritz, ta không thể phân biệt một trị riêng ma với một trị riêng kép thực sự nếu không làm thêm.

## Trực giao hóa lại

Có ba cách khắc phục. Chúng khác nhau ở những gì chúng giữ trực giao và ở chi phí của chúng.

- Trực giao hóa lại đầy đủ trực giao hóa $w$ với mọi vectơ trước, như quá trình Arnoldi làm. Với hai lượt Gram-Schmidt, nó giữ $\lVert V_k^{\mathsf T} V_k - I \rVert$ gần $\varepsilon_{\mathrm{mach}}$, với chi phí khoảng $4 n k^{2}$ flop (hai lượt $2 n k^{2}$) và bộ nhớ cho $V_k$ của @sec:arn-arnoldi.
- **Trực giao hóa lại chọn lọc**, của Parlett và Scott [@parlettscott1979], chỉ trực giao hóa $w$ với các vectơ Ritz đã hội tụ, tức là những vectơ có $\beta_k \lvert s_{ki} \rvert \le \sqrt{\varepsilon_{\mathrm{mach}}} \lVert T_k \rVert$. Theo @eq:arn-paige, đây là những hướng duy nhất mà vectơ mới có thể mất tính trực giao. Các vectơ Ritz chỉ được lập khi chúng hội tụ.
- Trực giao hóa lại một phần, của Simon [@simon1984], ước lượng các tích trong $v_i^{\mathsf T} v_{k + 1}$ bằng một hệ thức truy hồi suy ra từ phần 1 của @thm:arn-paige. Khi một ước lượng vượt $\sqrt{\varepsilon_{\mathrm{mach}}}$, nó trực giao hóa với các vectơ Lanczos trước. Simon đã chứng minh rằng tính nửa trực giao này là đủ: khi đó các giá trị Ritz chính xác như với trực giao hóa lại đầy đủ.

Hàm Go `Lanczos` có các chế độ `None`, `Full` và `Selective`. Phép thử `TestDiagHundred` chạy 99 bước trên $\operatorname{diag}(1, \dots, 100)$ từ vectơ toàn số một. Với `None`, phần tử lớn nhất của $V^{\mathsf T} V - I$ vượt 0.1, với `Full` nó dưới $10^{-13}$, và với `Selective` nó dưới $10^{-6}$, khi mỗi vectơ mới được trực giao hóa với các vectơ Ritz đã hội tụ. @exr:arn-compute-laplacian so sánh các chế độ trên ma trận 5 điểm.

::: check chk:arn-finite
1. Sau $k$ bước, một cặp Ritz có phần dư $10^{-10}$, và $\lVert A \rVert = 8$. Theo @eq:arn-paige với $c = 1$, thành phần của $v_{k + 1}$ theo vectơ Ritz của nó có thể lớn cỡ nào?
2. Vì sao một trị riêng ma không thể xảy ra trong số học chính xác?
3. Vì sao trực giao hóa lại chọn lọc cần ít vectơ hơn trực giao hóa lại đầy đủ?
:::
