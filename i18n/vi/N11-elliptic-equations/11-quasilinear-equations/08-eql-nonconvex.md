---
title: "Khi không có nghiệm"
source: content/N11-elliptic-equations/11-quasilinear-equations/08-eql-nonconvex.md
source_hash: "2162ed75"
translator: agent
reviewed_by: ""
---

## Một đường tròn cong theo hướng ngược lại

Với hai vòng, ta không tìm được màng *đối xứng tròn* nào ở trên độ cao $\operatorname{arcosh} R$. Có thể có một màng khác không? Và nếu giá trị trên đường tròn trong thay đổi, có thể có một màng chỉ cao ở một phía không? Mệnh đề sau cho một cận cho mọi nghiệm cùng một lúc. Cận này chỉ dùng các giá trị trên đường tròn ngoài.

::: proposition prop:eql-annulus (Một cận không phụ thuộc vào vòng trong)
Đặt $U = \{ x \in \mathbb{R}^2 : 1 < |x| < R \}$. Giả sử $u \in C^2(U)$ là một nghiệm của phương trình mặt cực tiểu, $u$ liên tục trên $\{ 1 < |x| \le R \}$, và $u \le 0$ khi $|x| = R$. Khi đó
$$ u(x) \le \operatorname{arcosh} R - \operatorname{arcosh} |x| \qquad \text{với } 1 < |x| \le R . $$ {#eq:eql-annulus}
:::

::: proof
Lấy $1 < \varrho < R$. Màng @eq:eql-catenoid với $c = \varrho$ là
$$ v_\varrho(x) = \varrho \, \Big( \operatorname{arcosh} \frac R\varrho - \operatorname{arcosh} \frac{|x|}\varrho \Big) , \qquad \varrho \le |x| \le R . $$
Hàm này bằng $0$ khi $|x| = R$, và độ dốc của nó tại $|x| = \varrho$ là $-\infty$. Gọi $m$ là giá trị lớn nhất của $u - v_\varrho$ trên biên của hình vành khăn $\varrho < |x| < R$. Theo @thm:eql-comparison, $u \le v_\varrho + m$ trong hình vành khăn này. Giả sử $m > 0$. Vì $u - v_\varrho \le 0$ khi $|x| = R$, có một điểm $x_1$ với $|x_1| = \varrho$ và $u(x_1) = v_\varrho(x_1) + m$. Với $s > 0$ và $e = \frac{x_1}{\varrho}$ ta được
$$ \frac{u(x_1 + se) - u(x_1)}{s} \le \frac{v_\varrho(x_1 + se) - v_\varrho(x_1)}{s} . $$
Khi $s \to 0$, vế phải tiến tới $-\infty$. Vế trái tiến tới $\nabla u(x_1) \cdot e$, một số hữu hạn, vì $x_1$ là một điểm của $U$. Đây là một mâu thuẫn. Vậy $m \le 0$ và $u \le v_\varrho$ khi $\varrho \le |x| \le R$. Ta cho $\varrho \to 1$.
:::

Giả sử $u$ là một nghiệm liên tục trên $\bar U$. Khi đó $u \le \operatorname{arcosh} R$ trên đường tròn trong. Vậy bài toán Dirichlet không có nghiệm nếu sợi dây phía trên đường tròn ngoài nằm ở độ cao $0$ và sợi dây phía trên đường tròn trong cao hơn $\operatorname{arcosh} R$ dù chỉ tại một điểm.

Chứng minh dựa vào độ dốc thẳng đứng. Tại nơi một hàm so sánh có độ dốc thẳng đứng, nghiệm không bao giờ chạm được nó. Trong một bài toán về hàm điều hòa, không có hàm nào như thế.

::: corollary cor:eql-puncture (Một điểm không thể giữ một màng)
Giả sử $u \in C^2$ là một nghiệm của phương trình mặt cực tiểu với $0 < |x| < R$ trong mặt phẳng, $u$ liên tục với $0 < |x| \le R$, và $u \le 0$ khi $|x| = R$. Khi đó $u \le 0$.
:::

::: proof
Lấy $0 < \varepsilon < R$. Hàm $\frac1\varepsilon u(\varepsilon x)$ là nghiệm của phương trình với $1 < |x| < \frac R\varepsilon$. Theo @prop:eql-annulus, $u(x) \le \varepsilon \operatorname{arcosh} \frac R\varepsilon - \varepsilon \operatorname{arcosh} \frac{|x|}\varepsilon$ với $|x| > \varepsilon$. Cả hai số hạng tiến tới $0$ khi $\varepsilon \to 0$, vì $\operatorname{arcosh} s \le \log 2s$.
:::

Ta không giả thiết gì về $u$ ở gần $0$. Hàm điều hòa $\log \frac{R}{|x|}$ cho thấy $\Delta u = 0$ cho phép có một điểm kỳ dị. Còn một màng xà phòng thì trượt khỏi đầu một cây kim.

::: remark rem:eql-jenkins-serrin (Những miền nào thích hợp)
Giả sử $U \subset \mathbb{R}^n$ bị chặn với biên thuộc lớp $C^2$. *Độ cong trung bình* của $\partial U$ là trung bình của các độ cong chính của nó, với dấu dương cho hình cầu. Jenkins và Serrin tìm ra điều kiện chính xác vào năm 1968 [@jenkinsserrin1968]. Bài toán Dirichlet cho phương trình mặt cực tiểu có nghiệm với mọi giá trị biên thuộc lớp $C^2$ khi và chỉ khi độ cong trung bình của $\partial U$ không âm tại mọi điểm. Trong mặt phẳng, điều này có nghĩa là $U$ lồi, nếu $U$ liên thông. Trong không gian, điều kiện này yếu hơn. Lấy một hình xuyến đặc có đường tâm là một đường tròn bán kính $\varrho_1$ và có thiết diện là một đĩa bán kính $\varrho_2$. Hình này không lồi, nhưng độ cong trung bình của mặt của nó không âm tại mọi điểm nếu $\varrho_1 \ge 2 \varrho_2$. @exr:eql-serrin hướng dẫn chứng minh phần tồn tại. Ở đó các hàm chắn cong thay cho các mặt phẳng của @sec:eql-boundary-gradient.
:::

## Một vế phải quá mạnh

Miền không phải là trở ngại duy nhất có thể có. Khi số chiều bằng $1$, mọi miền là một khoảng nên đều lồi, nhưng bài toán sau vẫn có thể không có nghiệm.

::: example ex:eql-one-dimension (Một cây cầu bị gãy)
Xét $-u'' = 1 + (u')^2$ trên $(0, \ell)$ với $u(0) = u(\ell) = 0$. Hàm $\theta = \arctan u'$ có đạo hàm $\frac{u''}{1 + (u')^2} = -1$. Vậy $\theta(x) = a - x$ và $u(x) = \log \cos(x - a) + b$. Hai giá trị biên chỉ bằng nhau khi $a = \frac \ell2$. Góc $\theta$ phải nằm giữa $- \frac\pi2$ và $\frac\pi2$ trong $(0, \ell)$, nên ta cần $\ell \le \pi$. Với $\ell < \pi$, nghiệm là
$$ u(x) = \log \frac{\cos(x - \ell/2)}{\cos(\ell/2)} , \qquad \max u = - \log \cos \frac \ell2 . $$ {#eq:eql-one-dimension}
Với $\ell = \pi$, hàm $\log \cos (x - a)$ không bị chặn, và không có nghiệm nào. Khi $\ell \to \pi$, giá trị lớn nhất của $u$ tiến tới vô cực. Với $\ell = 3$ nó là $2.65$, và với $\ell = 3.1$ nó là $3.87$.
:::

Ở đây ngay bước 1 của kế hoạch đã không còn đúng: không có cận nào cho $|u|$. Gọi $Tv$ là nghiệm của $-u'' = 1 + (v')^2$ với giá trị $0$ tại hai đầu mút. Khi đó $u = tTu$ có nghĩa là $-u'' = t \, (1 + (u')^2)$, và như ở trên, bài toán này có nghiệm khi và chỉ khi $t\ell < \pi$. Khi $t \to \frac\pi\ell$, các nghiệm tiến ra vô cực, như trong @fig:eql-homotopy (b). Trong một hình cầu của $\mathbb{R}^n$, phương trình $-\Delta u = 1 + |\nabla u|^2$ có dáng điệu tương tự, và kích thước tới hạn được cho bởi một trị riêng (@exr:eql-one-plus). Nếu vế phải bị chặn thì điều này không thể xảy ra (@exr:eql-bounded-right).

| Bài toán | Đại lượng bị chặn | Đại lượng không có cận |
|:--|:--|:--|
| màng trên một miền lồi đều | $\lvert u\rvert$, $\lvert\nabla u\rvert$, $[\nabla u]_\gamma$ | không có |
| màng trên một hình vành khăn | $\lvert u\rvert$ | $\lvert\nabla u\rvert$ tại đường tròn trong |
| $-u'' = 1 + (u')^2$, $\ell \ge \pi$ | không có | $\lvert u\rvert$ |

::: check chk:eql-nonconvex
1. Hai vòng có bán kính $1$ và $3$, và sợi dây ngoài có độ cao $0$. Sợi dây trong có độ cao nằm giữa $1.5$ và $1.8$. Có màng nào là đồ thị không?
2. Trong chứng minh của @prop:eql-annulus, vì sao cần $\varrho > 1$?
3. Hãy nêu một hàm cho thấy @cor:eql-puncture sai với $\Delta u = 0$ và $n = 3$.
4. Hãy kiểm tra điều kiện $\varrho_1 \ge 2 \varrho_2$ của @rem:eql-jenkins-serrin tại những điểm của hình xuyến đặc nằm gần trục của nó nhất.
:::
