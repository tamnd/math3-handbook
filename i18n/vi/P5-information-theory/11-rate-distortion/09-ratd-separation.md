---
title: "Sự tách rời khi có độ méo"
source: content/P5-information-theory/11-rate-distortion/09-ratd-separation.md
source_hash: "dc71a54d"
translator: agent
reviewed_by: ""
---

Một nguồn phải đi qua một kênh có nhiễu, và kênh này quá yếu để cho một bản sao chính xác. Trong Chương 9, câu chuyện kết thúc ở đó. Bây giờ ta tìm bản sao tốt nhất mà kênh cho phép.

Nguồn cho các chữ cái độc lập $V_1, V_2, \ldots$ có phân phối $p$ trên $\mathcal{V}$, và $d$ là một hàm độ méo với các câu trả lời trong $\hat{\mathcal{V}}$. Kênh không nhớ và có dung lượng $C$. Ta dùng kênh một lần cho mỗi chữ cái. Vậy một mã có độ dài $n$ là một mã nguồn-kênh như trong @def:ccth-source-channel, nhưng bộ giải mã $g : \mathcal{Y}^n \to \hat{\mathcal{V}}^n$ của mã này cho các câu trả lời. Độ méo trung bình của mã là $\mathbb{E} \, d(V^n, \hat V^n)$, trong đó $\hat V^n$ là từ trả lời.

::: theorem thm:ratd-separation (Sự tách rời khi có độ méo) {lean="none: chưa có trong Mathlib"}
Cho các chữ cái của nguồn độc lập và có phân phối $p$, và cho kênh không nhớ và có dung lượng $C$.

1. Nếu $D \ge D_{\min}$ và $R(D) < C$ thì với mỗi $\delta > 0$ và mọi $n$ đủ lớn, có một mã có độ dài $n$ với độ méo trung bình không vượt quá $D + \delta$.
2. Nếu một mã nào đó với một độ dài $n$ nào đó có độ méo trung bình không vượt quá $D$ thì $R(D) \le C$.
:::

::: proof
*Phần 1.* Chọn $R$ với $R(D) < R < C$. Theo @thm:ratd-coding, với mọi $n$ đủ lớn, có một mã nguồn với $M \le 2^{nR}$ từ và độ méo trung bình không vượt quá $D + \frac\delta2$. Theo @thm:ccth-coding, có các mã kênh với ít nhất $2^{nR}$ từ mã và với các sai số lớn nhất $\mu_n \to 0$. Bộ mã hóa nguồn cho một số $m$, và mã kênh gửi số này.

Nếu số đó đến đúng thì câu trả lời là câu trả lời của mã nguồn. Nếu số đến sai thì độ méo không vượt quá giá trị lớn nhất $d_{\max}$ của $d$. Với *mỗi* số $m$, xác suất nhận một số sai không vượt quá $\mu_n$. Vậy độ méo trung bình không vượt quá $D + \frac\delta2 + d_{\max} \mu_n$, và với mọi $n$ đủ lớn, số này không vượt quá $D + \delta$.

*Phần 2.* Gọi $D' \le D$ là độ méo trung bình của mã, $X^n$ là đầu vào của kênh và $Y^n$ là đầu ra của kênh. Theo @lem:ratd-words, theo @thm:mutu-data-processing cho xích $V^n \to X^n \to Y^n \to \hat V^n$, và theo @thm:cpty-n-letters, ta có
$$ n R(D) \le n R(D') \le I(V^n; \hat V^n) \le I(X^n; Y^n) \le n C . $$ {#eq:ratd-separation}
:::

Cho $C > 0$, và gọi $D^*$ là số $D$ nhỏ nhất với $R(D) \le C$. Số này tồn tại, vì $R$ liên tục. Theo phần 2, không có mã nào, với bất kỳ độ dài nào, có độ méo trung bình nhỏ hơn $D^*$. Ở phía trên $D^*$, ta có $R(D) < C$, vì $R$ giảm ngặt cho đến khi bằng 0. Vậy theo phần 1, mỗi độ méo trung bình lớn hơn $D^*$ đều có thể đạt được với các từ dài. Định lý không nói liệu có một mã nào có độ méo trung bình đúng bằng $D^*$ hay không.

::: example ex:ratd-coin-bsc (Hai đồng xu qua một kênh)
Kênh nhị phân đối xứng với nhiễu 0.11 có dung lượng $1 - h(0.11) = 0.5001$.

*Một đồng xu cân đối.* Phương trình $1 - h(D) = 1 - h(0.11)$ cho $D^* = 0.11$. Nhưng nếu ta gửi mỗi lần tung nguyên như nó vốn có thì tỉ lệ bit sai cũng là 0.11. Vậy kết quả tốt nhất đạt được mà không cần mã nào, ngay tại $n = 1$ và không có độ trễ. Điều này cũng đúng với mỗi nhiễu $q < \frac12$: bit cân đối có $R(q) = 1 - h(q) = C$.

*Một đồng xu có xác suất 0.2.* Bây giờ $R(D) = h(0.2) - h(D)$. Phương trình $0.7219 - h(D) = 0.5001$ cho $D^* = 0.0356$. Các lần tung gửi đi không qua mã vẫn có tỉ lệ sai 0.11. Vậy ở đây các mã dài có thể loại bỏ hai phần ba số lỗi.
:::

Vì sao đồng xu cân đối lại may mắn như vậy? Trong @eq:ratd-separation, mọi bước đều là đẳng thức đối với đồng xu này. Bit cân đối là đầu vào tốt nhất của kênh, và kênh là kênh thử tốt nhất của bit cân đối. Đối với đồng xu thứ hai, cả hai câu này đều sai.

@fig:ratd-separation cho thấy một mặt khác của đồng xu cân đối. Một cách làm tách rời được thiết kế cho một mức nhiễu.

::: figure fig:ratd-separation {fig=p5-ratd-separation width=0.9}
Một đồng xu cân đối qua kênh nhị phân đối xứng với nhiễu $q$. Đường thẳng là tỉ lệ sai khi không dùng mã, và theo định lý, không có mã nào xuống dưới đường này. Đoạn nằm ngang là giới hạn cho các cách làm tách rời với mã nguồn được thiết kế cho $D = 0.11$. Một cách làm như vậy hoạt động với mỗi mức nhiễu dưới 0.11, nhưng nhiễu ít hơn không làm kết quả tốt hơn.
:::

Mã nguồn của cách làm này đã làm mất 11 phần trăm số bit trước khi kênh tác động đến chúng. Một kênh tốt hơn không thể trả lại các bit đó. Các bit gửi đi không qua mã thì tốt lên theo mỗi cải tiến của kênh. Nếu nhiễu lớn hơn 0.11 thì đường thẳng cho thấy rằng không có cách làm nào giữ được tỉ lệ 0.11.

Vậy định lý nói rằng hai máy tách rời là đủ *trong giới hạn*, đối với một kênh mà ta đã biết. Định lý không nói rằng hai máy như vậy là lựa chọn tốt nhất cho các từ ngắn, hay cho một kênh thay đổi.

::: check chk:ratd-separation
1. Một bit cân đối đi qua một kênh không nhớ có $C = \frac12$, mỗi bit dùng kênh một lần. Tỉ lệ sai trung bình 0.1 có thể đạt được không? Còn 0.12 thì sao?
2. Ta được dùng kênh hai lần cho mỗi chữ cái. Điều kiện nào thay cho $R(D) < C$?
3. Trong chứng minh, ta dùng ở đâu việc sai số *lớn nhất* của mã kênh là nhỏ?
:::
