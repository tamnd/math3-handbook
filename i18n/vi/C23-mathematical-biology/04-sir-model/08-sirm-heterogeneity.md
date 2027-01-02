---
title: Tiêm chủng và những người không như nhau
source: content/C23-mathematical-biology/04-sir-model/08-sirm-heterogeneity.md
source_hash: "3495e74a"
translator: agent
reviewed_by: ""
---

Một vắc-xin làm cho một số người có miễn dịch trước khi bệnh đến. Tỉ phần nào phải có miễn dịch để bệnh không thể tăng? Và việc những người nào có miễn dịch có quan trọng không?

## Tiêm chủng

Cho một tỉ phần $p$ của quần thể được tiêm chủng trước khi bệnh đến. Giả sử vắc-xin bảo vệ hoàn toàn mỗi người được tiêm với xác suất $e$, và không bảo vệ chút nào trong trường hợp còn lại. Trong mô hình SIR @eq:sirm-sir, những người được bảo vệ bắt đầu trong lớp những người đã loại khỏi quá trình lây.

::: proposition prop:sirm-vaccination (Độ bao phủ làm dừng sự tăng trưởng) {lean="none: chứng minh áp dụng phần 3 của định lý quy mô cuối cùng của chương này, định lý này chưa có dạng Lean ở đây"}
Cho $R_0 > 1$, $p \in [0, 1]$ và $e \in (0, 1]$. Cho $i_0 > 0$ và $s_0 = 1 - p e - i_0 > 0$.

1. Nếu $p e \ge 1 - 1/R_0$, thì $i$ giảm ngặt ngay từ đầu.
2. Nếu $p e < 1 - 1/R_0$ và $i_0 < 1 - p e - 1/R_0$, thì lúc đầu $i$ tăng ngặt.

Vậy sự tăng trưởng dừng với mọi điểm xuất phát nhỏ khi và chỉ khi $p \ge (1 - 1/R_0)/e$.
:::

::: proof
Theo phần 3 của @thm:sirm-final-size, $i$ giảm ngặt nếu $R_0 s_0 \le 1$, và lúc đầu $i$ tăng ngặt nếu $R_0 s_0 > 1$. Trong trường hợp 1, $R_0 s_0 < R_0 (1 - p e) \le 1$. Trong trường hợp 2, $R_0 s_0 = R_0 (1 - p e - i_0) > 1$.
:::

Số $1 - 1/R_0$ là **ngưỡng miễn dịch cộng đồng** của mô hình SIR. Khi tỉ phần này của quần thể có miễn dịch, một cách ngẫu nhiên, một người đang nhiễm lây nhiễm trung bình cho nhiều nhất một người khác. Với $R_0 = 2.5$, ngưỡng là $0.6$. Khi đó một vắc-xin có hiệu lực $0.8$ cần độ bao phủ tiêm chủng $0.75$. Một vắc-xin làm giảm độ dễ nhiễm của mỗi người được tiêm theo thừa số $1 - e$ cũng cho số $R_0 (1 - p e)$, và do đó cho cùng độ bao phủ. Britton, Ball và Trapman đưa ra cả hai quy tắc [@brittonballtrapman2020].

Mệnh đề giả thiết rằng những người có miễn dịch được chọn ngẫu nhiên. Một dịch bệnh không chọn ngẫu nhiên. Một dịch bệnh lây nhiễm trước hết những người gặp nhiều người khác, hoặc những người dễ mắc bệnh hơn người khác.

## Độ dễ nhiễm không đều

Cho mỗi người có một độ dễ nhiễm $x \ge 0$. Một người dễ nhiễm có độ dễ nhiễm $x$ bị nhiễm với tốc độ $x \lambda(t)$, trong đó lực lây nhiễm $\lambda(t) = \beta i(t)$ như nhau với mọi người. Gọi $X$ là độ dễ nhiễm của một người được chọn ngẫu nhiên, với $\mathbb{E} X = 1$, và giả sử mọi người đang nhiễm có khả năng lây nhiễm như nhau. Đặt $\Lambda(t) = \int_0^t \lambda$. Vậy trong mục này $\Lambda$ là lực lây nhiễm cộng dồn theo thời gian (một tích phân theo thời gian), không phải chính lực đó như ở Mục 4.3. Một người có độ dễ nhiễm $x$ vẫn chưa bị nhiễm tại thời điểm $t$ với xác suất $e^{-x \Lambda(t)}$. Vậy trong một quần thể lớn, lúc đầu của một dịch bệnh và với $\Lambda \ge 0$,
$$ S(\Lambda) = \mathbb{E} e^{-X \Lambda} , \qquad R(\Lambda) = R_0 \, \mathbb{E}\big[ X e^{-X \Lambda} \big] . $$ {#eq:sirm-heterogeneity}
Ở đây $S$ là tỉ phần chưa bị nhiễm. Một người đang nhiễm lây nhiễm với tốc độ $\beta \, \mathbb{E}[X e^{-X\Lambda}]$ trong thời gian trung bình $1/\gamma$. Vậy $R(\Lambda)$, với $R_0 = \beta/\gamma$, là số sinh sản sau khi lực lây nhiễm cộng dồn đạt $\Lambda$. Với $X = 1$ không đổi, ta được $S = e^{-\Lambda}$ và $R = R_0 S$, như ở Mục 4.2.

Mô hình là $\Lambda' = \beta i$ và $i' = \beta i \, \mathbb{E}[X e^{-X\Lambda}] - \gamma i$. Khi đó $(S + i)' = -\gamma i = -\Lambda'/R_0$. Với $S(0) = 1$ và $i(0) \to 0$, một nghiệm có $i \to 0$ kết thúc tại một $\Lambda_\infty$ với $\Lambda_\infty = R_0 (1 - S(\Lambda_\infty))$. Nếu $\mathbb{E} X^2 = \infty$, vế phải của mô hình không nhất thiết liên tục Lipschitz tại $\Lambda = 0$. Vậy ta lấy phương trình này làm định nghĩa của quy mô cuối cùng.

::: theorem thm:sirm-heterogeneity (Độ dễ nhiễm không đều làm giảm các tỉ phần bị nhiễm) {lean="none: chứng minh dùng các kỳ vọng và bất đẳng thức Jensen; Mathlib có ConvexOn.map_integral_le, nhưng định lý chưa được hình thức hóa ở đây"}
Cho $X \ge 0$ là một biến ngẫu nhiên với $\mathbb{E} X = 1$, cho $R_0 > 1$, và cho $S$ và $R$ như trong @eq:sirm-heterogeneity.

1. Với mọi $\Lambda \ge 0$, $R(\Lambda) \le R_0 S(\Lambda)$. Dấu bằng chỉ xảy ra nếu $\Lambda = 0$ hoặc $X$ là hằng.
2. Hàm $R$ giảm ngặt từ $R_0$ xuống $0$, nên $R(\Lambda_h) = 1$ với đúng một $\Lambda_h > 0$. Tỉ phần chưa bị nhiễm tại đó là $S_h = S(\Lambda_h) \ge 1/R_0$, với dấu bằng khi và chỉ khi $X$ là hằng.
3. Phương trình $\Lambda = R_0 (1 - S(\Lambda))$ có đúng một nghiệm $\Lambda_\infty > 0$. Quy mô cuối cùng $z_X = 1 - S(\Lambda_\infty)$ thỏa mãn $z_X \le z$, trong đó $z$ là nghiệm của $1 - z = e^{-R_0 z}$ trong $(0, 1)$. Dấu bằng xảy ra khi và chỉ khi $X$ là hằng.
:::

::: proof
1\. Cho $Y$ là một biến ngẫu nhiên độc lập với $X$ và có cùng phân phối, và cho $\Lambda > 0$. Vì $x \mapsto e^{-x\Lambda}$ giảm, tích $(X - Y)(e^{-X\Lambda} - e^{-Y\Lambda})$ là $\le 0$, và nó $< 0$ ở nơi $X \ne Y$. Các số hạng của nó khả tích, vì $X e^{-Y\Lambda} \le X$. Vậy
$$ 0 \ge \mathbb{E}\big[ (X - Y)(e^{-X\Lambda} - e^{-Y\Lambda}) \big] = 2 \, \mathbb{E}\big[ X e^{-X\Lambda} \big] - 2 \, \mathbb{E} X \; \mathbb{E} e^{-X\Lambda} , $$
và $\mathbb{E} X = 1$ cho $R(\Lambda) \le R_0 S(\Lambda)$. Dấu bằng buộc $X = Y$ hầu chắc chắn. Nếu $X$ không là hằng, có một $c$ với $\mathbb{P}(X < c) > 0$ và $\mathbb{P}(X \ge c) > 0$. Khi đó $\mathbb{P}(X < c \le Y) = \mathbb{P}(X < c) \, \mathbb{P}(Y \ge c) > 0$, nên $X = Y$ không đúng. Tại $\Lambda = 0$ cả hai vế đều bằng $R_0$.

2\. Với $\Lambda_1 < \Lambda_2$ ta có $X e^{-X\Lambda_1} \ge X e^{-X\Lambda_2}$, ngặt ở nơi $X > 0$, và $\mathbb{P}(X > 0) > 0$ vì $\mathbb{E} X = 1$. Vậy $R$ giảm ngặt. Cận $X e^{-X\Lambda} \le X$ và định lý hội tụ bị trội chỉ ra rằng $R$ liên tục, với $R(0) = R_0 > 1$ và $R(\Lambda) \to 0$ khi $\Lambda \to \infty$. Vậy $\Lambda_h$ tồn tại và duy nhất. Phần 1 cho $1 = R(\Lambda_h) \le R_0 S_h$, với dấu bằng chỉ khi $X$ là hằng. Với $X = 1$ ta được $S_h = e^{-\Lambda_h} = 1/R_0$.

3\. Đặt $H(\Lambda) = R_0 (1 - \mathbb{E} e^{-X\Lambda})$. Mỗi hàm $\Lambda \mapsto 1 - e^{-x\Lambda}$ lõm và tăng, nên $H$ lõm, tăng và liên tục, với $H(0) = 0$ và $H \le R_0$. Khi $\Lambda \downarrow 0$, các thương $(1 - e^{-X\Lambda})/\Lambda$ tăng tới $X$. Theo định lý hội tụ đơn điệu, $H(\Lambda)/\Lambda \to R_0 > 1$, nên $H(\Lambda) > \Lambda$ với $\Lambda > 0$ nhỏ. Ngoài ra $H(\Lambda) < \Lambda$ với $\Lambda > R_0$, nên $H$ có một điểm bất động trong $(0, R_0]$. Giả sử $0 < \Lambda_1 < \Lambda_2$ là các điểm bất động. Hàm lõm $g = H - \mathrm{id}$ có $g(0) = g(\Lambda_1) = g(\Lambda_2) = 0$. Với $0 < \Lambda < \Lambda_1$, tính lõm trên $[\Lambda, \Lambda_2]$ cho $g(\Lambda) \le 0$, trái với $g > 0$ gần $0$. Vậy $\Lambda_\infty$ là duy nhất, và $g > 0$ trên $(0, \Lambda_\infty)$ và $g < 0$ sau đó.

Điều tương tự đúng cho $H_1(\Lambda) = R_0 (1 - e^{-\Lambda})$, tức là trường hợp $X = 1$. Nghiệm của nó là $\Lambda_1 = R_0 z$, vì $1 - e^{-R_0 z} = z$. Bất đẳng thức Jensen cho hàm lồi $x \mapsto e^{-x\Lambda}$ cho $\mathbb{E} e^{-X\Lambda} \ge e^{-\Lambda}$, nên $H \le H_1$. Bất đẳng thức là ngặt với $\Lambda > 0$ nếu $X$ không là hằng, vì hàm này lồi ngặt. Khi đó $\Lambda_\infty = H(\Lambda_\infty) \le H_1(\Lambda_\infty)$, nên $\Lambda_\infty \le \Lambda_1$, ngặt nếu $X$ không là hằng. Cuối cùng $z_X = 1 - S(\Lambda_\infty) = \Lambda_\infty / R_0$ và $z = \Lambda_1 / R_0$.
:::

Vậy độ dễ nhiễm không đều làm giảm cả điểm mà ở đó dịch bệnh ngừng tăng lẫn quy mô cuối cùng của nó. Lý do là phần 1: dịch bệnh loại trước hết những người có $X$ lớn, và độ dễ nhiễm trung bình của những người còn lại giảm nhanh hơn $S$.

::: corollary cor:sirm-gamma (Một phân phối gamma của độ dễ nhiễm) {lean="none: phụ thuộc vào định lý ở trên, định lý này chưa được hình thức hóa ở đây"}
Cho $X$ có phân phối gamma với trung bình $1$ và phương sai $v > 0$, và cho $R_0 > 1$. Khi đó $R = R_0 S^{1 + v}$. Dịch bệnh ngừng tăng khi tỉ phần $1 - R_0^{-1/(1 + v)}$ đã bị nhiễm. Quy mô cuối cùng $z$ là nghiệm trong $(0, 1)$ của $(1 - z)^v (1 + v R_0 z) = 1$.
:::

::: proof
Phân phối có tham số hình dạng $k = 1/v$, tham số tỉ lệ $v$ và mật độ $x^{k - 1} e^{-x/v} / (\Gamma(k) v^k)$. Vậy
$$ S(\Lambda) = \int_0^\infty e^{-x\Lambda} \frac{x^{k - 1} e^{-x/v}}{\Gamma(k) v^k} \, dx = (1 + v\Lambda)^{-1/v} , $$
bằng phép đổi biến $y = x (1 + v\Lambda)/v$. Cũng vậy, với $x^k$ thay cho $x^{k - 1}$, $\mathbb{E}[X e^{-X\Lambda}] = (1 + v\Lambda)^{-1/v - 1} = S^{1 + v}$. Vậy $R = R_0 S^{1 + v}$, và $R = 1$ khi $S = R_0^{-1/(1 + v)}$. Với quy mô cuối cùng, $\Lambda_\infty = R_0 z$ và $1 - z = (1 + v R_0 z)^{-1/v}$, tức là phương trình của hệ quả. Theo phần 3 của @thm:sirm-heterogeneity, nó có một nghiệm trong $(0, 1)$.
:::

Hệ quả là công thức của Gomes và các cộng sự cho ngưỡng miễn dịch cộng đồng, với $v$ là bình phương hệ số biến thiên của họ [@gomes2022, equations (13) and (14)]. Phương trình (28) của họ là quy mô cuối cùng. Với $R_0 = 2.5$:

| $v$ | $0$ | $0.5$ | $1$ | $2$ |
| --- | --- | --- | --- | --- |
| ngừng tăng tại | $0.6$ | $0.4571$ | $0.3675$ | $0.2632$ |
| quy mô cuối cùng | $0.8926$ | $0.7247$ | $0.6$ | $0.4417$ |

Với $v = 1$, quy mô cuối cùng là $1 - 1/R_0$ với mọi $R_0 > 1$, vì $(1 - z)(1 + R_0 z) = 1$ cho $z = 1 - 1/R_0$. @fig:sirm-gamma cho thấy điểm mà ở đó sự tăng trưởng dừng theo $R_0$.

::: figure fig:sirm-gamma {fig=c23-sirm-gamma width=0.7}
Tỉ phần bị nhiễm $1 - R_0^{-1/(1 + v)}$ tại đó một dịch bệnh ngừng tăng, cho một phân phối gamma của độ dễ nhiễm với trung bình $1$ và phương sai $v$. Đường cong nét đứt $v = 0$ là ngưỡng $1 - 1/R_0$ cho những người như nhau.
:::

## Hai nghiên cứu về COVID-19

Ngày 23 tháng 6 năm 2020, Britton, Ball và Trapman công bố trực tuyến một mô hình với các nhóm tuổi và ba mức hoạt động xã hội [@brittonballtrapman2020]. Trong mỗi nhóm tuổi, một nửa số người có mức hoạt động bình thường, một phần tư có một nửa mức đó và một phần tư có gấp đôi. Người ta trộn lẫn theo tỉ lệ với mức hoạt động của họ, như trong @ex:sirm-two-groups. Các biện pháp phòng ngừa nhân mọi tốc độ tiếp xúc với một thừa số $\alpha < 1$ ngay từ đầu, và chúng chấm dứt khi dịch bệnh thứ nhất kết thúc. Lấy $\alpha$ nhỏ nhất mà sau đó không dịch bệnh thứ hai nào có thể bắt đầu. Khi đó tỉ phần mà dịch bệnh thứ nhất lây nhiễm là mức miễn dịch cộng đồng do dịch bệnh tạo ra, ký hiệu $h_D$. Các tác giả ghi chú rằng $h_D$ chỉ phụ thuộc vào ma trận thế hệ kế tiếp, không phụ thuộc vào các phân phối của thời gian tiềm ẩn và thời gian lây nhiễm. Với mô hình SIR theo nhóm, đây là @cor:sirm-final-groups. Bảng 1 của họ cho các phần trăm này:

| quần thể | $R_0 = 2$ | $R_0 = 2.5$ | $R_0 = 3$ |
| --- | --- | --- | --- |
| người như nhau, $1 - 1/R_0$ | $50$ | $60$ | $66.7$ |
| nhóm tuổi | $46.0$ | $55.8$ | $62.5$ |
| mức hoạt động | $37.7$ | $46.3$ | $52.5$ |
| tuổi và mức hoạt động | $34.6$ | $43.0$ | $49.1$ |

Hàng của các mức hoạt động là một phép tính với một phương trình, như trong @ex:sirm-two-groups, và @exr:sirm-bbt yêu cầu tính nó với hai nhóm. Hàm `ActivityHerd` của phần ví dụ cho $37.67$, $46.33$ và $52.48$. Các tác giả viết rằng các số của họ là "an illustration of how population heterogeneity affects herd immunity rather than an exact value or even a best estimate" (một minh họa cho việc tính không đồng nhất của quần thể ảnh hưởng thế nào đến miễn dịch cộng đồng, chứ không phải một giá trị chính xác, thậm chí cũng không phải một ước lượng tốt nhất) [@brittonballtrapman2020].

Năm 2022, Gomes và các cộng sự khớp các mô hình có phân phối gamma của độ dễ nhiễm hoặc của mức phơi nhiễm với các dịch bệnh COVID-19 ở Anh và Scotland [@gomes2022]. Họ giả thiết một tỉ lệ tử vong trên số người nhiễm là $0.9$ phần trăm. Với virus của đầu năm 2020, họ ước lượng ngưỡng miễn dịch cộng đồng là $25$ đến $27$ phần trăm ở Anh, với $R_0$ khoảng $2.7$. Với Scotland, họ ước lượng $26$ đến $29$ phần trăm, với $R_0$ khoảng $2.9$. Các số này phụ thuộc vào mô hình, vào tỉ lệ tử vong và vào dữ liệu. Với các biến thể sau này, vốn lây lan dễ hơn, các tác giả dự kiến các ngưỡng cao hơn [@gomes2022].

::: pitfall pit:sirm-herd-goal (Ngưỡng không phải là điểm kết thúc)
Điểm mà ở đó sự tăng trưởng dừng không phải là quy mô cuối cùng. Sau điểm đó, những người đang nhiễm vẫn lây nhiễm cho người khác, và dịch bệnh vượt ngưỡng, như ở Mục 4.2. Nếu không có biện pháp nào, phân phối gamma với $v = 1$ và $R_0 = 2.5$ làm dừng sự tăng trưởng tại $0.3675$, nhưng dịch bệnh kết thúc tại $0.6$. Một ngưỡng loại này cũng giả thiết rằng miễn dịch kéo dài và người ta không thay đổi hành vi.
:::

::: check chk:sirm-heterogeneity
1. Tìm độ bao phủ làm dừng sự tăng trưởng với $R_0 = 3$ và một vắc-xin có hiệu lực $0.9$.
2. Cho $X$ nhận các giá trị $0$ và $2$ với xác suất $1/2$ mỗi giá trị, và cho $R_0 = 2.5$. Tìm $S(\Lambda)$, $R(\Lambda)$ và tỉ phần bị nhiễm khi sự tăng trưởng dừng.
3. Vì sao phần 1 của chứng minh cần một bản sao độc lập $Y$ của $X$, mà không dùng chính $X$?
:::
