---
title: "Làm trơn một bản ghi có nhiễu"
source: content/C6-signal-processing/01-lti-systems/01-ltis-opening.md
source_hash: "eebeed2e"
translator: agent
reviewed_by: ""
---

## Tín hiệu theo thời gian rời rạc

::: definition def:ltis-signal (Tín hiệu theo thời gian rời rạc)
Một [tín hiệu]{.idx} theo thời gian rời rạc là một hàm $x \colon \mathbb{Z} \to \mathbb{C}$. Ta viết các giá trị của nó với dấu ngoặc vuông, $x[n]$, và gọi $n$ là thời điểm, $x[n]$ là một mẫu. Một tín hiệu là [hữu hạn]{.idx} nếu chỉ có hữu hạn mẫu khác $0$. [Năng lượng]{.idx} của $x$ là $\sum_n \lvert x[n] \rvert^2$, một số hoặc $\infty$. Với $1 \le p < \infty$, $\ell^p$ là không gian các tín hiệu mà $\lVert x \rVert_p = \big( \sum_n \lvert x[n] \rvert^p \big)^{1/p}$ hữu hạn. Không gian $\ell^\infty$ gồm các tín hiệu bị chặn, với $\lVert x \rVert_\infty = \sup_n \lvert x[n] \rvert$. Phép dời $S$ làm trễ một tín hiệu một bước: $(Sx)[n] = x[n-1]$.
:::

::: lean def:ltis-signal
:::

Trong cuốn sách này $\ell^p$ nghĩa là $\ell^p(\mathbb{Z})$ với giá trị phức, trừ khi một chương nói khác. Đó là không gian $L^p$ của độ đo đếm trên $\mathbb{Z}$. Vậy các bất đẳng thức Hölder và Minkowski đúng, và $\ell^p$ là một [[banach-space]]. Các tín hiệu có năng lượng hữu hạn là các tín hiệu trong $\ell^2$, một không gian Hilbert với $\langle x, y \rangle = \sum_n \overline{x[n]}\, y[n]$.

Một tổng lấy theo mọi $n \in \mathbb{Z}$, nếu không nói gì thêm, thì hội tụ tuyệt đối, nên thứ tự các số hạng không quan trọng. Một bản ghi bắt đầu từ thời điểm $0$ trở thành một tín hiệu trên $\mathbb{Z}$ với $x[n] = 0$ khi $n < 0$. Các bản ghi là thực, nhưng tính toán với $e^{i\omega n} = \cos \omega n + i \sin \omega n$ dễ hơn tính toán với riêng từng phần của nó.

## Một âm đi vào, chính âm đó đi ra

Đây là ba bộ làm trơn đặt cạnh nhau:
$$ \begin{gathered} y[n] = \frac{x[n-1] + x[n] + x[n+1]}{3}, \qquad y[n] = \frac{x[n-1] + 2 x[n] + x[n+1]}{4}, \\[4pt] y[n] = 0.9\, y[n-1] + 0.1\, x[n] . \end{gathered} $$ {#eq:ltis-three}
Công thức thứ ba chỉ cho $y[n]$ khi đã biết $y[n-1]$. Với một bản ghi bắt đầu từ thời điểm $0$, ta xuất phát từ trạng thái nghỉ, tức $y[n] = 0$ khi $n < 0$, rồi lần lượt tính $y[0], y[1], \dots$.

Đưa âm $x[n] = e^{i\omega n}$ vào bộ làm trơn thứ hai. Ở đây $\omega$ là tần số tính theo radian trên mẫu. Vì $x[n-1] = e^{-i\omega} x[n]$ và $x[n+1] = e^{i\omega} x[n]$ nên
$$ y[n] = \Big( \frac14 e^{-i\omega} + \frac12 + \frac14 e^{i\omega} \Big) e^{i\omega n} = \frac{1 + \cos \omega}{2}\, e^{i\omega n} = \cos^2\!\Big( \frac{\omega}{2} \Big)\, e^{i\omega n} . $$ {#eq:ltis-cos-squared}
Đầu ra là chính âm đó, nhân với một số không phụ thuộc $n$. Một âm chậm đi qua gần như nguyên vẹn. Âm nhanh nhất có $\omega = \pi$ và là $1, -1, 1, -1, \dots$. Bộ làm trơn này loại bỏ nó.

Trung bình cộng của ba số kề nhau cho số $\frac13(1 + 2\cos\omega)$. Tại $\omega = \pi$ số này bằng $-\frac13$. Vậy một phần ba của âm nhanh nhất đi qua, với dấu ngược lại.

Với bộ lọc đệ quy, ta thử $y[n] = c\, e^{i\omega n}$. Phương trình đòi hỏi $c = 0.9\, c\, e^{-i\omega} + 0.1$, nên
$$ c = \frac{0.1}{1 - 0.9\, e^{-i\omega}} . $$ {#eq:ltis-recursion-factor}
Số này bằng $1$ tại $\omega = 0$ và bằng $\frac{0.1}{1.9} = \frac{1}{19}$ tại $\omega = \pi$. Ở khoảng giữa nó không phải số thực. Độ lớn $\lvert c \rvert$ cho biết âm đi ra lớn đến đâu, còn góc của nó cho biết âm trễ bao nhiêu.

::: example ex:ltis-smoothers (Ba bộ làm trơn trên một bản ghi)
Bản ghi của @fig:ltis-smoothers là $x[n] = \cos \frac{2\pi n}{100} + w[n]$. Các $w[n]$ là các số ngẫu nhiên độc lập, có phân phối chuẩn với trung bình $0$ và độ lệch chuẩn $0.4$. Ta so sánh các đầu ra với côsin trên 300 mẫu $100 \le n < 400$. Căn bậc hai của trung bình bình phương sai số của bản ghi là $0.386$. Trung bình cộng của ba số kề nhau giảm nó xuống $0.217$, và các trọng số $\frac14, \frac12, \frac14$ giảm nó xuống $0.229$. Bộ lọc đệ quy cho $0.350$. Nhưng phần lớn sai số này là do trễ: so với côsin dời đi 8 mẫu thì sai số là $0.128$.

Âm của tín hiệu có $\omega = \frac{2\pi}{100}$. Tại đó số trong @eq:ltis-recursion-factor có độ lớn $0.859$ và góc $-0.507$. Vậy đầu ra trễ $0.507/\omega = 8.07$ mẫu, và chiều cao của nó còn $86$ phần trăm.
:::

## Hai tính chất chung

::: definition def:ltis-lti (Hệ tuyến tính bất biến theo thời gian)
Cho $V$ là một không gian vectơ các tín hiệu với $S(V) = V$. Một [hệ]{.idx} trên $V$ là một ánh xạ $T$ từ $V$ vào tập các tín hiệu. Một **hệ tuyến tính bất biến theo thời gian** là một ánh xạ tuyến tính $T$ với $T(Sx) = S(Tx)$ với mọi $x \in V$.
:::

::: lean def:ltis-lti
:::

Tuyến tính nghĩa là ta được tách một đầu vào thành nhiều phần rồi cộng các đầu ra. Bất biến theo thời gian nghĩa là khi đầu vào bị trễ thì đầu ra trễ đúng chừng ấy và không thay đổi gì khác. Ta viết LTI, từ cụm từ tiếng Anh *linear time-invariant*, thay cho *tuyến tính bất biến theo thời gian*.

Hai bộ làm trơn đầu là LTI trên không gian mọi tín hiệu. Bộ lọc đệ quy là LTI trên không gian $V$ gồm các tín hiệu bằng $0$ trước một thời điểm nào đó, và thời điểm này có thể phụ thuộc vào tín hiệu. Nếu đầu vào đến muộn một bước thì toàn bộ phép tính từ trạng thái nghỉ chạy muộn một bước.

Hệ $y[n] = x[n]^2$ bất biến theo thời gian nhưng không tuyến tính. Hệ $y[n] = x[2n]$ cứ hai mẫu thì giữ một mẫu. Nó tuyến tính, nhưng không bất biến theo thời gian: với $x = Sz$ nó cho $z[2n - 1]$, trong khi đầu ra bị làm trễ là $z[2n - 2]$.

Vì sao một âm giữ nguyên tần số? Âm $e_\omega[n] = e^{i\omega n}$ thỏa mãn $S e_\omega = e^{-i\omega} e_\omega$, nên nó là một [[eigenvector]] của phép dời. Một hệ LTI $T$ trên một không gian chứa $e_\omega$ khi đó có $S(Te_\omega) = T(Se_\omega) = e^{-i\omega}\, Te_\omega$. Vậy $y = Te_\omega$ thỏa mãn $y[n-1] = e^{-i\omega} y[n]$ với mọi $n$, tức là $y[n] = y[0]\, e^{i\omega n}$. Mục 1.5 tính số $y[0]$ với mỗi tần số.

::: check chk:ltis-opening
1. Đưa $x[n] = \cos \pi n$ vào từng bộ làm trơn trong ba bộ. Đầu ra là gì?
2. Với âm $e^{i\omega n}$ nào có $0 \le \omega \le \pi$ thì đầu ra của trung bình cộng của ba số kề nhau bằng $0$? Một chu kỳ của âm này có bao nhiêu mẫu?
3. Hệ $y[n] = n\, x[n]$ có tuyến tính không? Nó có bất biến theo thời gian không?
:::
