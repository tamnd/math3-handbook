---
title: Bootstrap tham số
source: content/P2-statistics/09-bootstrap/06-boot-parametric.md
source_hash: "4acf8eb5"
translator: agent
reviewed_by: ""
---

Bootstrap ở các mục trước không giả thiết gì về $F$. Khi ta tin vào một mô hình $\{P_\theta : \theta \in \Theta\}$, ta có thể ước lượng $F$ tốt hơn $F_n$: bằng phân phối đã khớp $P_{\hat\theta}$. Lấy mẫu lại từ phân phối đã khớp cho ta bootstrap tham số. Nó cho các phân phối bootstrap trơn, nó sửa được trường hợp giá trị lớn nhất, và nó cho giá trị p của các kiểm định về mô hình.

## Lấy mẫu lại từ một mô hình đã khớp

::: definition def:boot-parametric (Bootstrap tham số)
Cho $\hat\theta$ là một ước lượng của $\theta$ trong mô hình $\{P_\theta\}$, chẳng hạn [[maximum-likelihood-estimator|ước lượng hợp lý cực đại]] (@def:mle-mle). **Bootstrap tham số** rút các mẫu $X_1^*, \dots, X_n^*$ i.i.d. từ $P_{\hat\theta}$ và tính thống kê trên mỗi mẫu. Sau đó sai số chuẩn, độ chệch và các khoảng tin cậy được tính từ các bản lặp như ở Mục 3 và 4.
:::

::: lean def:boot-parametric
:::

Thay đổi duy nhất là phân phối mà ta rút mẫu từ đó. Trong gói Go, `Resample` rút từ $F_n$. Một phiên bản tham số thay nó bằng một hàm rút từ $P_{\hat\theta}$, chẳng hạn bằng phép biến đổi phân vị của P1 (@thm:quantile-transform), và giữ nguyên phần còn lại của mã.

::: example ex:boot-parametric-median (Trung vị của một mẫu mũ)
Hai mươi thời gian chờ được mô phỏng từ phân phối mũ với trung bình 1 (hạt giống 32). Trung bình của chúng là $\bar x = 1.018$ và trung vị là 0.730. Trong mô hình mũ, ước lượng hợp lý cực đại của trung bình là $\bar x$. Bootstrap tham số rút 2000 mẫu cỡ 20 từ phân phối mũ với trung bình 1.018 và cho sai số chuẩn 0.225 cho trung vị. Bootstrap phi tham số, với 2000 mẫu lấy lại của dữ liệu, cho 0.190. @fig:boot-parametric cho thấy hai phân phối bootstrap.
:::

::: figure fig:boot-parametric {fig=p2-boot-parametric width=0.82}
Các phân phối bootstrap của trung vị của 20 thời gian chờ có phân phối mũ, mỗi phân phối từ 2000 bản lặp. (a) Bootstrap tham số, từ phân phối mũ đã khớp, là trơn. (b) Bootstrap phi tham số tập trung trên một vài giá trị gần giữa dữ liệu. Các đường nét đứt đánh dấu trung vị mẫu 0.730.
:::

Câu trả lời nào gần sự thật hơn? Công thức mẫu lớn của @prop:sdist-quantile-asymptotic cho sai số chuẩn $\frac{1}{2 f(m)\sqrt n}$ với một trung vị $m$. Với phân phối mũ có trung bình $\mu$, trung vị là $\mu \ln 2$ và mật độ tại đó là $\frac{1}{2\mu}$, nên công thức cho $\frac{\mu}{\sqrt n}$. Giá trị thế vào của nó là $\frac{1.018}{\sqrt{20}} = 0.228$. Bootstrap tham số khớp với nó, vì cả hai đều dùng mô hình.

## Lại là giá trị lớn nhất

Với một mẫu đều trên $(0, \theta)$, bootstrap tham số rút từ phân phối đều trên $(0, X_{(n)})$. Khi đó phân phối của $X_{(n)}^*$ là liên tục, không có nguyên tử tại $X_{(n)}$. Còn hơn thế nữa. Một biến đều trên $(0, a)$ bằng $a$ nhân với một biến đều trên $(0, 1)$, nên khi biết dữ liệu, $\frac{X_{(n)}^*}{X_{(n)}}$ có phân phối của giá trị lớn nhất của $n$ biến đều trên $(0, 1)$. Đó cũng là phân phối của $\frac{X_{(n)}}{\theta}$. Vậy
$$ \frac{n(X_{(n)} - X_{(n)}^*)}{X_{(n)}} \quad \text{và} \quad \frac{n(\theta - X_{(n)})}{\theta} $$
có đúng cùng một phân phối, với mọi $n$. Bootstrap tham số tái tạo phân phối của sai số tương đối mà không có sai số nào, và sự thất bại của @thm:boot-max-fails biến mất.

## Kiểm định một mô hình

Chương 6 trình bày đầy đủ về kiểm định và giá trị p. Ở đây ta cần một ý. Một [[test-statistic|thống kê kiểm định]] $T$ lớn khi dữ liệu không phù hợp với một [[null-hypothesis|giả thuyết]] $H_0$. [[p-value|Giá trị p]] của giá trị quan sát $t$ là $P(T \ge t)$ (@def:hyt-p-value), tính dưới $H_0$. Một giá trị p nhỏ là bằng chứng chống lại $H_0$. Khi phân phối của $T$ dưới $H_0$ không có công thức, bootstrap tham số ước lượng nó: rút mẫu từ phân phối đã khớp dưới $H_0$ và đếm xem $T^* \ge t$ thường xuyên đến mức nào.

::: example ex:boot-exponential-test (Phân phối có phải là mũ không?)
Với phân phối mũ, độ lệch chuẩn bằng trung bình, nên hệ số biến thiên $T = \frac{S}{\bar X}$ phải gần 1. Với 20 thời gian chờ của @ex:boot-parametric-median, nó bằng $t = 0.921$. Ta rút $B = 999$ mẫu cỡ 20 từ phân phối mũ với trung bình 1.018 (hạt giống 41) và tính $T^*$ cho mỗi mẫu. Trong số đó, 517 mẫu có $T^* \ge 0.921$, nên giá trị p bootstrap là $\frac{1 + 517}{1 + 999} = 0.518$. Dữ liệu không cho bằng chứng nào chống lại mô hình mũ.
:::

Tỉ số $\frac{S}{\bar X}$ không thay đổi khi mọi giá trị được nhân với cùng một số. Vậy phân phối của nó dưới mô hình mũ là như nhau với mọi trung bình, và trung bình đã khớp không quan trọng. Trong trường hợp này, kiểm định bootstrap có mức chính xác, như Mục 8 chỉ ra.

::: pitfall pit:boot-parametric-model (Bootstrap tham số tin vào mô hình)
Bootstrap tham số thừa hưởng mọi giả thiết của mô hình. Nếu dữ liệu không có phân phối mũ, một sai số chuẩn tính từ các mẫu mũ có thể khác xa sự thật, và không có gì trong các bản lặp cảnh báo ta. Hãy kiểm tra mô hình trước, bằng một đồ thị hoặc một kiểm định như @ex:boot-exponential-test, hoặc báo cáo bootstrap phi tham số bên cạnh nó.
:::

::: check chk:boot-parametric
1. Trong mô hình Poisson, hãy mô tả bootstrap tham số của thống kê $\bar X^2$.
2. Với một mô hình chuẩn được khớp bằng hợp lý cực đại, phân phối bootstrap tham số của $\bar X^*$ khi biết dữ liệu là gì?
3. Vì sao phân phối của $\frac{S}{\bar X}$ là như nhau với mọi phân phối mũ?
:::
