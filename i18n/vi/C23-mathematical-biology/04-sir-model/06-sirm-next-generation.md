---
title: Nhiều loại người đang nhiễm
source: content/C23-mathematical-biology/04-sir-model/06-sirm-next-generation.md
source_hash: "b96412e9"
translator: agent
reviewed_by: ""
---

Sốt rét truyền từ người sang muỗi và từ muỗi trở lại người. Một người không bao giờ lây nhiễm cho một người khác. Vậy số nào quyết định việc bệnh có thể tăng hay không, và số đó đếm cái gì?

## Các ngăn của người đang nhiễm

Giả sử một mô hình có $m$ ngăn của người đang nhiễm, với các số người hoặc các tỉ phần $x = (x_1, \dots, x_m)$, và các biến khác $y$, chẳng hạn những người dễ nhiễm. Cho $(0, y^*)$ là một điểm cân bằng không có lây nhiễm. Gần điểm này, phần đang nhiễm xấp xỉ là nghiệm của một hệ tuyến tính
$$ x' = (F - V) x . $$ {#eq:sirm-linear-types}
Ma trận $F \ge 0$ chứa các ca lây nhiễm mới: $F_{ij}$ là tốc độ mà những người đang nhiễm của ngăn $j$ gây ra các ca lây nhiễm mới trong ngăn $i$. Ma trận $V$ chứa mọi thay đổi khác. Phần tử $V_{ii}$ là tốc độ mà người ta rời ngăn $i$, do hồi phục, chết hoặc chuyển đi. Với $i \ne j$, số $-V_{ij}$ thường là tốc độ chuyển từ ngăn $j$ sang ngăn $i$. Trong mô hình SIR gần $s = s^*$, ta có $m = 1$, $F = \beta s^*$ và $V = \gamma$.

::: definition def:sirm-next-generation (Ma trận thế hệ kế tiếp) {lean="none: định nghĩa là một tích các ma trận; số sinh sản cần bán kính phổ, mà bộ sách không gắn với Lean ở đây"}
Cho $F \ge 0$ và $V$ là các ma trận thực $m \times m$, cho $V$ khả nghịch, và cho $V^{-1} \ge 0$. **Ma trận thế hệ kế tiếp** của cách tách $(F, V)$ là $K = F V^{-1}$. Bán kính phổ $R_0 = \rho(F V^{-1})$ của nó là số sinh sản cơ bản của cách tách.
:::

Đây là ý nghĩa của $K$. Cho $V_{ij} \le 0$ với $i \ne j$, và cho một người đi vào ngăn $j$ khi $x$ còn nhỏ. Khi đó phần tử $(V^{-1})_{kj}$ là thời gian trung bình mà người này ở trong ngăn $k$. Vậy $K_{ij} = \sum_k F_{ik} (V^{-1})_{kj}$ là số trung bình các ca lây nhiễm mới trong ngăn $i$ mà người này gây ra [@vandendriessche2002]. Như vậy $K$ biến một thế hệ các ca lây nhiễm thành thế hệ tiếp theo, và $R_0$ là thừa số tăng trưởng mỗi thế hệ về lâu dài. Van den Driessche và Watmough lấy tên này từ Diekmann, Heesterbeek và Metz [@diekmannheesterbeekmetz1990]. Mục 3.4 đã gặp cùng ma trận này với các lần sinh ở vị trí của các ca lây nhiễm mới. Cũng như ở đó, $s(A)$ là hoành độ phổ của một ma trận $A$, tức là phần thực lớn nhất của một trị riêng. Nó không liên quan gì đến tỉ phần dễ nhiễm $s$.

::: theorem thm:sirm-next-generation (Ngưỡng của ma trận thế hệ kế tiếp) {lean="none: chứng minh dùng định lý Perron-Frobenius của A2 và các định lý tuyến tính hóa của N4, các định lý này chưa có dạng Lean trong bộ sách này"}
Cho $F \ge 0$ và $V$ là các ma trận thực $m \times m$, với $V$ khả nghịch và $V^{-1} \ge 0$. Cho ma trận $A = F - V$ có các phần tử ngoài đường chéo $\ge 0$, và cho $A + cI$ bất khả quy với một $c > 0$ nào đó sao cho $A + cI \ge 0$. Đặt $R_0 = \rho(F V^{-1})$ và $\lambda = s(A)$.

1. Hai số $\lambda$ và $R_0 - 1$ cùng âm, cùng bằng $0$ hoặc cùng dương.
2. Nếu $R_0 < 1$, điểm $0$ là một điểm cân bằng ổn định của $x' = A x$, và mọi nghiệm dần tới $0$.
3. Nếu $R_0 > 1$, điểm $0$ là một điểm cân bằng không ổn định của $x' = A x$.
4. Nếu $R_0 = 1$, điểm $0$ ổn định, và mọi nghiệm dần tới một bội của một vectơ $w > 0$. Nghiệm xuất phát từ $w$ là hằng, nên $0$ không hút nó.
:::

::: proof
*Bước 1: các vectơ Perron.* Đặt $B = A + cI$. Ma trận này $\ge 0$ và bất khả quy, nên theo phần 1 của @thm:man-perron-frobenius, số $r = \rho(B) > 0$ là một trị riêng của $B$ với một vectơ riêng $w > 0$. Mỗi trị riêng $\mu$ của $A$ cho trị riêng $c + \mu$ của $B$, nên $c + \operatorname{Re} \mu \le \lvert c + \mu \rvert \le r$. Số thực $r - c$ là một trị riêng của $A$, nên $\lambda = r - c$ và $A w = \lambda w$. Ma trận $B^{\mathsf T}$ cũng bất khả quy, vì một đường đi từ $j$ đến $i$ của $B$ là một đường đi từ $i$ đến $j$ của $B^{\mathsf T}$. Vậy có một $v > 0$ với $v^{\mathsf T} A = \lambda v^{\mathsf T}$.

*Bước 2: dấu.* Đặt $M = V^{-1} F \ge 0$. Khi đó $V^{-1} A = M - I$, và $A w = \lambda w$ cho
$$ M w = w + \lambda u , \qquad u = V^{-1} w . $$
Mỗi hàng của $V^{-1}$ là $\ge 0$, và không hàng nào bằng $0$, vì $V^{-1}$ khả nghịch. Vì $w > 0$, điều này cho $u > 0$. Đặt $\varepsilon = \min_i u_i / w_i > 0$, để $u \ge \varepsilon w$.

Nếu $\lambda > 0$, thì $M w \ge (1 + \lambda \varepsilon) w$. Vì $M \ge 0$ giữ các bất đẳng thức, quy nạp cho $M^t w \ge (1 + \lambda\varepsilon)^t w$. Với tổng hàng lớn nhất $\lVert \cdot \rVert_\infty$, điều này cho $(1 + \lambda\varepsilon)^t \min_i w_i \le \lVert M^t \rVert_\infty \max_i w_i$. Công thức Gelfand @thm:man-gelfand cho $\rho(M) \ge 1 + \lambda\varepsilon > 1$.

Nếu $\lambda < 0$, thì $M w \le (1 + \lambda\varepsilon) w$, nên $w^{\mathsf T} M^{\mathsf T} \le (1 + \lambda\varepsilon) w^{\mathsf T}$. Phần 1 của @lem:popm-spectral-tools cho $M^{\mathsf T}$ cho $\rho(M) = \rho(M^{\mathsf T}) \le 1 + \lambda\varepsilon < 1$.

Nếu $\lambda = 0$, thì $M w = w$, nên $\rho(M) \ge 1$, và phần 1 của @lem:popm-spectral-tools cho $\rho(M) \le 1$.

Cuối cùng $F V^{-1} = V M V^{-1}$ đồng dạng với $M$, nên $R_0 = \rho(M)$. Ba trường hợp của $\lambda$ cho ba trường hợp của $R_0$, và phần 1 được chứng minh.

*Bước 3: hệ tuyến tính.* Theo @thm:lsys-exp-solution, các nghiệm là $x(t) = e^{tA} x_0$.

Cho $R_0 < 1$. Khi đó $\lambda < 0$, nên mọi trị riêng của $A$ có phần thực âm. @thm:lzn-attracting cho $f(x) = Ax$ cho $\delta > 0$, $C \ge 1$ và $\nu > 0$ với $\lvert e^{tA} x_0 \rvert \le C e^{-\nu t} \lvert x_0 \rvert$ khi $\lvert x_0 \rvert < \delta$. Với một $x_0$ lớn hơn, áp dụng điều này cho $\delta x_0 / (2 \lvert x_0 \rvert)$ và nhân với $2 \lvert x_0 \rvert / \delta$. Vậy cận đúng với mọi $x_0$, và phần 2 được chứng minh.

Cho $R_0 > 1$. Khi đó $\lambda > 0$, và nghiệm xuất phát từ $\eta w$ là $\eta e^{\lambda t} w$. Với mọi $\eta > 0$, nghiệm này rời khỏi hình cầu bán kính $1$, nên $0$ không ổn định.

Cho $R_0 = 1$, nên $\lambda = 0$ và $r = c$. Theo phần 2 của @thm:man-perron-frobenius, $c$ là một nghiệm đơn của $\det(\mu I - B) = \det((\mu - c) I - A)$, nên $0$ là một trị riêng đơn của $A$. Cho $\mu \ne 0$ là một trị riêng khác. Nếu $\operatorname{Re} \mu = 0$, thì $\lvert c + \mu \rvert^2 = c^2 + (\operatorname{Im} \mu)^2 > c^2 = r^2$, điều này sai. Vậy $\operatorname{Re} \mu < 0$. Chọn tỉ lệ của $v$ để $v^{\mathsf T} w = 1$, và đặt $E = \{ y : v^{\mathsf T} y = 0 \}$. Vì $v^{\mathsf T} A = 0$, ma trận $A$ biến $E$ vào $E$, và $\mathbb{R}^m$ là tổng của $E$ và đường thẳng qua $w$. Lấy một cơ sở có vectơ đầu tiên là $w$ và các vectơ còn lại sinh ra $E$. Trong cơ sở này, $A$ có các khối $0$ và $A_E$ trên đường chéo, nên $\det(\mu I - A) = \mu \det(\mu I - A_E)$. Vì nghiệm $0$ là nghiệm đơn, mọi trị riêng của $A_E$ có phần thực âm. Lập luận của trường hợp $R_0 < 1$, cho $y' = A_E y$ trên $E$, cho $\lvert e^{tA} y \rvert \le C e^{-\nu t} \lvert y \rvert$ với $y \in E$. Bây giờ viết $x_0 = (v^{\mathsf T} x_0) w + y$ với $y \in E$. Khi đó
$$ e^{tA} x_0 = (v^{\mathsf T} x_0) w + e^{tA} y \to (v^{\mathsf T} x_0) w , $$
và $\lvert e^{tA} x_0 \rvert \le C' \lvert x_0 \rvert$ với một hằng số $C'$. Điều này cho phần 4.
:::

@thm:popm-metzler của Mục 3.4 cho phần 1 khi $V_{ij} \le 0$ với $i \ne j$. Chứng minh ở đây đòi hỏi ít hơn, và các vectơ $w$ và $v$ của nó cho phần 4. Van den Driessche và Watmough chứng minh các phần 1 đến 3 không cần tính bất khả quy, với $V_{ij} \le 0$ ngoài đường chéo, bằng lý thuyết ma trận M [@vandendriessche2002, Theorem 2]. @exr:sirm-ngm-general yêu cầu trường hợp này.

## Điểm cân bằng của toàn bộ mô hình

Cho toàn bộ mô hình là $x' = f(x, y)$ và $y' = g(x, y)$, với một điểm cân bằng $(0, y^*)$. Không có người đang nhiễm thì không có ca lây nhiễm mới, nên $f(0, y) = 0$ với mọi $y$. Vậy đạo hàm của $f$ theo $y$ bằng $0$ tại $(0, y^*)$, và ma trận Jacobi tại đó có các khối
$$ J = \begin{pmatrix} F - V & 0 \\ J_3 & J_4 \end{pmatrix} . $$
Vậy $\det(\mu I - J) = \det(\mu I - F + V) \det(\mu I - J_4)$, và các trị riêng của $J$ là các trị riêng của $F - V$ và các trị riêng của $J_4$. Cho $F$ và $V$ thỏa mãn các giả thiết của @thm:sirm-next-generation, hoặc các giả thiết của @exr:sirm-ngm-general. Cho mọi trị riêng của $J_4$ có phần thực âm: không có lây nhiễm thì các biến khác ổn định lại. Nếu $R_0 < 1$, mọi trị riêng của $J$ có phần thực âm, và @thm:lzn-attracting chỉ ra rằng $(0, y^*)$ hút mọi nghiệm gần nó. Nếu $R_0 > 1$, thì $J$ có một trị riêng với phần thực dương, và $(0, y^*)$ không ổn định theo @exr:lzn-unstable-not-stable. Đây là Định lý 2 của van den Driessche và Watmough [@vandendriessche2002].

Trong mô hình lưu hành địa phương @eq:sirm-endemic, lấy $x = I$ và $y = S$, với điểm cân bằng $(0, 1)$. Khi đó $F = \beta$, $V = \gamma + \mu$ và $J_4 = -\mu < 0$, nên $R_0 = \beta/(\gamma + \mu)$ như ở Mục 4.5. Trong mô hình SIR của Mục 4.2, mọi điểm $(s, 0)$ đều là một điểm cân bằng, và $J_4 = 0$. Ở đó lập luận không nói gì, và Mục 4.2 quyết định vấn đề một cách trực tiếp.

Tại $R_0 = 1$, phép tuyến tính hóa không quyết định gì. Van den Driessche và Watmough tìm ra các mô hình mà ở đó các điểm cân bằng có lây nhiễm tồn tại với $R_0 < 1$ gần $1$. Khi đó một mầm lây nhiễm không đủ nhỏ vẫn có thể khởi đầu một dịch bệnh [@vandendriessche2002]. Vậy $R_0 < 1$ chỉ là một phát biểu về các số nhỏ người đang nhiễm.

## Một bệnh có muỗi

::: example ex:sirm-ross (Mô hình của Ross cho bệnh sốt rét)
Năm 1911 Ross viết mô hình này cho bệnh sốt rét, như Bacaër trình bày [@bacaer2008, Chapter 14, pages 85 to 87]. Một nơi có $N$ người, trong đó $I$ người đang nhiễm, và $n$ con muỗi, trong đó $i$ con đang nhiễm. Một con muỗi đốt với tốc độ $b$. Một vết đốt truyền bệnh từ một con muỗi sang một người với xác suất $p'$, và từ một người sang một con muỗi với xác suất $p$. Người hồi phục với tốc độ $a$, và muỗi chết với tốc độ $m$:
$$ I' = b p' i \, \frac{N - I}{N} - a I , \qquad i' = b p (n - i) \frac{I}{N} - m i . $$
Ross lấy $m = (\ln 3)/10$, $a = (\ln 2)/90$ và $b = \ln(8/7)$ mỗi ngày, với $p' = 1/3$ và $p = 1/4$. Tại $I = i = 0$, hệ tuyến tính là $I' = b p' i - a I$ và $i' = (b p n/N) I - m i$. Cả hai ngăn đang nhiễm đều có thể tạo ra các ca lây nhiễm mới, nên cách tách thứ nhất là
$$ F = \begin{pmatrix} 0 & b p' \\ b p n/N & 0 \end{pmatrix} , \quad V = \begin{pmatrix} a & 0 \\ 0 & m \end{pmatrix} , \quad K = \begin{pmatrix} 0 & b p'/m \\ b p n/(a N) & 0 \end{pmatrix} . $$
Một người đang nhiễm ở trạng thái đang nhiễm trong thời gian trung bình $1/a$ và bị đốt $b n/N$ lần mỗi ngày, nên $K_{21}$ đếm số muỗi mà người này lây nhiễm. Cũng vậy, $K_{12}$ đếm số người mà một con muỗi đang nhiễm lây nhiễm. Khi đó $K^2$ là ma trận đường chéo có cả hai phần tử trên đường chéo bằng
$$ R_{\mathrm{R}} = \frac{b^2 p p' n}{a m N} , $$
và do đó $\rho(K) = \sqrt{R_{\mathrm{R}}}$. Một thế hệ của $K$ là một bước từ một người sang một con muỗi, hoặc từ một con muỗi sang một người.

Cách tách thứ hai chỉ đếm các ca lây nhiễm mới ở người. Khi đó một con muỗi được tính là một giai đoạn của sự lây nhiễm của người đã lây cho nó:
$$ F_2 = \begin{pmatrix} 0 & b p' \\ 0 & 0 \end{pmatrix} , \quad V_2 = \begin{pmatrix} a & 0 \\ -b p n/N & m \end{pmatrix} , \quad K_2 = \begin{pmatrix} R_{\mathrm{R}} & b p'/m \\ 0 & 0 \end{pmatrix} . $$
Ở đây $V_2^{-1} \ge 0$, ma trận $F_2 - V_2$ giống $F - V$, và $\rho(K_2) = R_{\mathrm{R}}$. Đây là số người mới bị nhiễm trên mỗi người đang nhiễm, tức là số của Bacaër [@bacaer2008, Chapter 14, page 88]. Bacaër ghi chú rằng cách đọc ngưỡng của Ross theo kiểu này có sau Ross. Cả hai cách tách đều cho ngưỡng $n^* = a m N / (b^2 p p')$, với $n^*/N = 0.569$ cho các số của Ross:

| $n/N$ | $R_{\mathrm{R}} = \rho(K_2)$ | $\rho(K)$ |
| --- | --- | --- |
| $0.5$ | $0.878$ | $0.937$ |
| $1$ | $1.756$ | $1.325$ |
| $2$ | $3.512$ | $1.874$ |
:::

Cả hai cách tách đều thỏa mãn @thm:sirm-next-generation, nên cả hai cho cùng một ngưỡng. Trên ngưỡng, hai số khác nhau, vì một thế hệ của $K_2$ là hai thế hệ của $K$. Ross kết luận rằng bệnh sốt rét phải biến mất khi số muỗi ít hơn $n^*$, nên không cần giết hết muỗi [@bacaer2008, Chapter 14, page 86].

::: pitfall pit:sirm-split (Số phụ thuộc vào cách tách)
Định lý cố định ngưỡng $1$, không cố định giá trị của $R_0$. Trong @ex:sirm-ross với $n/N = 2$, hai cách tách cho $1.874$ và $3.512$. Để chấm dứt bệnh sốt rét, số muỗi phải giảm xuống dưới $n^* = N/1.756$, nên $1 - 1/3.512 = 71.5$ phần trăm số muỗi phải mất đi. Quy tắc $1 - 1/R_0$ của mô hình SIR, với số $1.874$, cho $46.6$ phần trăm, và như vậy là không đủ. Trước khi bạn dùng một giá trị của $R_0$, hãy kiểm tra xem nó tính những ca lây nhiễm nào là một thế hệ.
:::

::: check chk:sirm-next-generation
1. Một mô hình SEIR tại $s = 1$ có $E' = \beta I - \kappa E$ và $I' = \kappa E - \gamma I$. Tìm $F$, $V$, $F V^{-1}$ và $R_0$ khi chỉ $E$ nhận các ca lây nhiễm mới.
2. Kiểm tra phần tử $1.325$ của bảng trong @ex:sirm-ross từ $n^*/N = 0.569$.
3. Bước 2 của chứng minh dùng $u > 0$, chứ không chỉ $u \ge 0$, ở đâu?
:::
