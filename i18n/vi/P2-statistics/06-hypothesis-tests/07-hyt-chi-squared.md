---
title: Kiểm định khi bình phương
source: content/P2-statistics/06-hypothesis-tests/07-hyt-chi-squared.md
source_hash: "f97f0a29"
translator: agent
reviewed_by: ""
---

P1 dùng [[chi-squared-statistic|thống kê khi bình phương]] của một bảng số đếm (@def:sim-chi-squared) để kiểm tra một mô phỏng, và phát biểu phân phối giới hạn của Pearson mà không chứng minh. Mục này suy ra nó từ định lý Wilks, rồi xử lý các tham số được ước lượng và các bảng với hai yếu tố.

Cho $n$ giá trị rơi vào $k$ ô, một cách độc lập, với các xác suất $p_1, \ldots, p_k$, và cho $O_i$ là số đếm của ô $i$. Vectơ các số đếm có phân phối đa thức, và hàm log hợp lý của nó là $\sum_i O_i \ln p_i$, sai khác một hằng số. Giá trị ước lượng hợp lý cực đại không ràng buộc là $\hat p_i = \frac{O_i}{n}$.

## Một phân phối cố định

Để kiểm định $H_0 : p = p^0$ với một vectơ $p^0$ cho trước, đặt $E_i = n p_i^0$. Thống kê của Pearson là $X^2 = \sum_i \frac{(O_i - E_i)^2}{E_i}$. Thống kê tỉ số hợp lý là
$$ G = -2 \ln \Lambda_n = 2 \sum_{i=1}^k O_i \ln \frac{O_i}{E_i} , $$
với $0 \ln 0 = 0$.

::: proposition prop:hyt-pearson-lr (Thống kê của Pearson xấp xỉ tỉ số hợp lý) {lean="none: needs the limit law of the multinomial counts in several dimensions and the second order expansion of the logarithm; the proof is long"}
Cho mọi $p_i^0 > 0$. Dưới $H_0$, $G - X^2 \to 0$ theo xác suất, và cả $G$ lẫn $X^2$ đều hội tụ theo phân phối tới $\chi^2(k-1)$.
:::

::: proof
Viết $O_i = E_i + \Delta_i$. Khi đó $\sum_i \Delta_i = 0$, và $\frac{\Delta_i}{\sqrt n}$ hội tụ theo phân phối theo định lý giới hạn trung tâm (@thm:clt), nên $\frac{\Delta_i}{E_i} \to 0$ theo xác suất. Với $|u| \le \frac12$, định lý Taylor cho $(1 + u) \ln(1 + u) = u + \frac{u^2}{2} + \rho(u)$ với $|\rho(u)| \le |u|^3$. Với $u_i = \frac{\Delta_i}{E_i}$, trên biến cố mọi $|u_i| \le \frac12$,
$$ G = 2 \sum_i E_i (1 + u_i) \ln(1 + u_i) = 2 \sum_i \Delta_i + \sum_i \frac{\Delta_i^2}{E_i} + 2 \sum_i E_i \rho(u_i) = X^2 + 2 \sum_i E_i \rho(u_i) . $$
Giá trị tuyệt đối của số hạng cuối không vượt quá $2 \sum_i \frac{|\Delta_i|^3}{E_i^2}$, có bậc $\frac{n^{3/2}}{n^2}$ và dần tới 0 theo xác suất. Biến cố đó có xác suất dần tới 1, nên $G - X^2 \to 0$ theo xác suất.

Mô hình là đơn hình mở gồm các vectơ $p$ có các thành phần dương và tổng bằng 1, có số chiều $k - 1$, và $H_0$ cố định cả $k - 1$ tọa độ tự do. Phần 2 của @thm:hyt-wilks cho $G \to \chi^2(k-1)$ theo phân phối, và định lý Slutsky cho cùng giới hạn đó với $X^2 = G - (G - X^2)$.
:::

Kiểm định bác bỏ khi $X^2 > \chi^2_{k-1, \alpha}$ là **kiểm định độ phù hợp** của Pearson. Karl Pearson công bố nó năm 1900, cùng với thống kê và xác suất của một giá trị lớn như vậy, mà ông gọi là “value of P” [@pearson1900; @miller2026p].

## Các tham số được ước lượng

Hầu hết các mô hình là các họ, không phải các phân phối đơn lẻ. Một con xúc xắc có thể cân đối; các số đếm các vụ ngựa đá có thể có phân phối Poisson với một trung bình chưa biết. Khi đó $H_0$ nói rằng $p = p(\theta)$ với một $\theta$ nào đó trong một tập mở của $\mathbb R^d$, với $d < k - 1$.

::: proposition prop:hyt-pearson-df (Số bậc tự do khi có tham số được ước lượng) {lean="none: the regularity conditions are not listed in the statement; Mathlib has no limit law of the maximum likelihood estimate of a multinomial model"}
Cho $\hat\theta$ là giá trị ước lượng hợp lý cực đại của $\theta$ từ các số đếm $O_1, \ldots, O_k$, và đặt $E_i = n p_i(\hat\theta)$. Dưới $H_0$ và các điều kiện chính quy, $X^2 = \sum_i \frac{(O_i - E_i)^2}{E_i}$ hội tụ theo phân phối tới $\chi^2(k-1-d)$.
:::

::: proof
Thống kê tỉ số hợp lý cho $H_0$ là $G = 2 \sum_i O_i \ln \frac{O_i}{E_i}$, với các $E_i$ của phát biểu. Tập các $p(\theta)$ có số chiều $d$ bên trong đơn hình có số chiều $k - 1$, nên phần 2 của @thm:hyt-wilks cho $G \to \chi^2(k-1-d)$. Lập luận Taylor của @prop:hyt-pearson-lr áp dụng được với các $E_i$ này, vì $\hat\theta$ vững và $O_i - E_i$ lại có bậc $\sqrt n$. Vậy $G - X^2 \to 0$ theo xác suất.
:::

Mỗi tham số được ước lượng làm mất một bậc tự do: phép khớp kéo các $E_i$ về phía các $O_i$, và $X^2$ co lại. Fisher đưa khái niệm bậc tự do vào thống kê năm 1922, trong một bài báo về kiểm định khi bình phương cho các bảng tiếp liên [@fisher1922b; @miller2026d].

::: example ex:hyt-horse-fit (Các vụ ngựa đá)
200 quân đoàn-năm của Bortkiewicz (@ex:desc-horse-kicks) có các số đếm 109, 65, 22, 3 và 1 ứng với 0, 1, 2, 3 và 4 người chết. Gộp 3 và 4 thành một ô “3 trở lên”, với số đếm 4, để không có số đếm kỳ vọng nào quá nhỏ. Trung bình Poisson ước lượng từ dữ liệu là $\hat\lambda = 0.61$ (@ex:cint-horse-kicks). Các số đếm kỳ vọng $200\,e^{-0.61} \frac{0.61^j}{j!}$ và phần còn lại là

| số người chết | 0 | 1 | 2 | 3 trở lên |
|---|---|---|---|---|
| quan sát | 109 | 65 | 22 | 4 |
| kỳ vọng | 108.67 | 66.29 | 20.22 | 4.82 |

Vậy $X^2 = 0.324$, với $4 - 1 - 1 = 2$ bậc tự do, và giá trị p là $P(\chi^2(2) > 0.324) = 0.851$. Thống kê tỉ số hợp lý là $G = 0.328$. Phân phối Poisson khớp tốt với dữ liệu. Nói chặt chẽ, $\hat\lambda$ phải được tính từ bốn số đếm đã gộp; trung bình của dữ liệu gốc khác nó rất ít.
:::

Hàm `PearsonFit` của `examples/P2/hypothesis` nhận các số đếm, các xác suất của các ô và số $d$ các tham số được ước lượng, và trả về $X^2$, $k - 1 - d$ và giá trị p.

## Tính độc lập trong một bảng

Một mẫu gồm $n$ đơn vị được phân loại theo hai yếu tố, với $r$ và $c$ mức. Số đếm $O_{ij}$ là số đơn vị có mức $i$ của yếu tố thứ nhất và mức $j$ của yếu tố thứ hai. Cho $R_i$ và $C_j$ là các tổng hàng và tổng cột. Giả thuyết không là hai yếu tố độc lập: $p_{ij} = a_i b_j$ với các xác suất hàng $a_i$ và các xác suất cột $b_j$ nào đó.

::: proposition prop:hyt-independence-test (Kiểm định tính độc lập) {lean="none: rests on prop:hyt-pearson-df"}
Dưới giả thiết độc lập, với mọi $a_i, b_j > 0$, thống kê
$$ X^2 = \sum_{i=1}^r \sum_{j=1}^c \frac{(O_{ij} - E_{ij})^2}{E_{ij}} , \qquad E_{ij} = \frac{R_i C_j}{n} , $$
hội tụ theo phân phối tới $\chi^2((r-1)(c-1))$.
:::

::: proof
Bảng có $k = rc$ ô. Dưới $H_0$, hàm log hợp lý là $\sum_i R_i \ln a_i + \sum_j C_j \ln b_j$, được cực đại hóa bởi các giá trị ước lượng $\hat a_i = \frac{R_i}{n}$ và $\hat b_j = \frac{C_j}{n}$, nên $E_{ij} = n \hat a_i \hat b_j = \frac{R_i C_j}{n}$. Giả thuyết không có $d = (r - 1) + (c - 1)$ tham số tự do, và @prop:hyt-pearson-df cho số bậc tự do $rc - 1 - (r - 1) - (c - 1) = (r - 1)(c - 1)$.
:::

Kiểm định bác bỏ khi $X^2 > \chi^2_{(r-1)(c-1), \alpha}$ là **kiểm định khi bình phương về tính độc lập**. Hàm `Independence` tính nó từ một bảng số đếm.

::: example ex:hyt-study-places (Sinh viên học ở đâu)
Minh hỏi 100 sinh viên sống trong ký túc xá và 100 sinh viên sống ở nhà xem họ học ở đâu nhiều nhất: trong thư viện, ở nhà hay trong quán cà phê. Các số đếm ở đây được mô phỏng với một hạt giống cố định từ hai bộ xác suất khác nhau.

| | thư viện | nhà | quán cà phê | tổng |
|---|---|---|---|---|
| ký túc xá | 44 | 35 | 21 | 100 |
| ở nhà | 28 | 36 | 36 | 100 |
| tổng | 72 | 71 | 57 | 200 |

Các số đếm kỳ vọng là 36, 35.5 và 28.5 trong mỗi hàng. Sáu số hạng của $X^2$ là 1.778, 0.007 và 1.974 trong mỗi hàng, nên $X^2 = 7.517$, với $(2 - 1)(3 - 1) = 2$ bậc tự do. Giá trị p là $P(\chi^2(2) > 7.517) = 0.0233$, và dữ liệu bác bỏ tính độc lập ở mức 5 phần trăm. Các số hạng cho thấy bảng lệch khỏi tính độc lập ở đâu: sinh viên ở ký túc xá dùng thư viện nhiều hơn và quán cà phê ít hơn (@fig:hyt-table).
:::

::: figure fig:hyt-table {fig=p2-hyt-table width=1}
Các biểu đồ khảm của bảng của Minh. Mỗi cột có độ rộng bằng tổng của nó: thư viện 72, nhà 71, quán cà phê 57. Phần dưới tô đậm là tỉ lệ sinh viên sống trong ký túc xá. Bên trái: dưới giả thiết độc lập, mọi tỉ lệ đều bằng 0.5. Bên phải: các tỉ lệ quan sát được 0.61, 0.49 và 0.37 giảm dần từ trái sang phải.
:::

::: pitfall pit:hyt-small-counts (Số đếm kỳ vọng nhỏ)
Phân phối khi bình phương là một giới hạn, và nó có thể kém khi một số $E_i$ nhỏ. Một quy tắc thông dụng đòi hỏi mọi $E_i \ge 5$, như P1 đã nói. Khi quy tắc không thỏa mãn, hãy gộp các ô hiếm, như với các vụ ngựa đá, hoặc tính giá trị p bằng mô phỏng từ phân phối dưới giả thuyết không, như trong P1, Chương 13. Đừng bỏ các ô hiếm: điều đó làm thay đổi giả thuyết.
:::

::: check chk:hyt-chi-squared
1. Một mô hình cho một bảng 6 ô có 2 tham số được ước lượng từ các số đếm. Kiểm định của Pearson có bao nhiêu bậc tự do?
2. Chứng minh rằng các tổng hàng của các $E_{ij}$ bằng các tổng hàng $R_i$ của bảng.
3. Trong một bảng 2 nhân 2, chứng minh rằng cả bốn $O_{ij} - E_{ij}$ có cùng giá trị tuyệt đối.
:::
