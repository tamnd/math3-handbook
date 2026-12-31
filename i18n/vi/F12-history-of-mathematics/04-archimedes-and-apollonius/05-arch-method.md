---
title: Tác phẩm Method
source: content/F12-history-of-mathematics/04-archimedes-and-apollonius/05-arch-method.md
source_hash: "2897cb76"
translator: agent
reviewed_by: ""
---

Method là một bức thư gửi Eratosthenes [@heath1912, p. 12]. Trong đó Archimedes kể ông đã tìm ra một số kết quả như thế nào trước khi chứng minh chúng [@heath1912, p. 13]:

> “một số điều lần đầu trở nên rõ ràng với tôi nhờ một phương pháp cơ học, dù sau đó chúng phải được chứng minh bằng hình học, vì việc khảo sát chúng bằng phương pháp nói trên không cho một chứng minh thực sự.”

Định lý đầu tiên mà Archimedes tìm ra bằng cơ học là định lý của @sec:arch-opening: một mảnh parabol bằng bốn phần ba tam giác của nó (p. 14).

## Mệnh đề 1 của Method

@fig:arch-lever cho thấy hình vẽ của Mệnh đề 1 (pp. 15-18), với các chữ cái của Heath. Mảnh $ABC$ nằm trên dây cung $AC$. Tiếp tuyến tại $C$ cắt đường thẳng song song với trục qua $A$ tại $F$. Đường thẳng $CB$ cắt $AF$ tại $K$, và $H$ nằm trên phần kéo dài của $CK$, với $KH = CK$. Archimedes lấy $CH$ làm đòn cân của một cái cân với điểm giữa $K$.

::: figure fig:arch-lever {fig=f12-arch-lever width=0.75}
Đòn bẩy của Method, Mệnh đề 1. Lát $MO$ của tam giác $CFA$ ở nguyên chỗ của nó. Lát $PO$ của mảnh chuyển tới $H$ thành $TG$. Hai lát cân bằng quanh $K$.
:::

Một đường thẳng song song với trục cắt $AC$ tại $O$, cắt đường cong tại $P$ và cắt $CF$ tại $M$. Theo một tính chất của parabol, $MO : OP = CA : AO$. Vậy $MO$, ở nguyên chỗ của nó, cân bằng với một đường thẳng $TG$ bằng $OP$ có tâm tại $H$. Sau đó Archimedes nói rằng “tam giác $CFA$ được tạo nên từ mọi đường thẳng song song như $MO$”, và mảnh được tạo nên từ các đường thẳng như $PO$ (p. 17). Vậy tam giác, ở nguyên chỗ của nó, cân bằng với mảnh đặt tại $H$.

[[centre-of-mass|Trọng tâm]] của tam giác là điểm $W$ của $KC$ với $CK = 3KW$. Theo định luật đòn bẩy, tam giác so với mảnh như $HK$ so với $KW$, nghĩa là như $3$ so với $1$. Tam giác $CFA$ bằng bốn lần tam giác $ABC$, nên mảnh bằng bốn phần ba $ABC$. Sau đó Archimedes viết rằng “lập luận đó đã cho một kiểu dấu hiệu rằng kết luận là đúng” (p. 17). Về chứng minh, ông gửi người đọc tới chứng minh bằng hình học của @sec:arch-quadrature.

**Phương pháp cơ học** của Archimedes tìm một diện tích hoặc một thể tích theo cách này. Cắt hai hình thành các lát song song. Cân bằng mỗi lát của hình chưa biết với một lát của một hình đã biết trên một đòn bẩy. Khi đó trọng tâm của hình đã biết cho độ lớn của hình chưa biết. Archimedes dùng phương pháp này để tìm ra các kết quả, và ông chứng minh chúng bằng [[method-of-exhaustion|phương pháp vét cạn]].

## Đòn bẩy theo tọa độ

Đặt dây cung trên trục $x$, với $A = (0, 0)$ và $C = (b, 0)$, và cho parabol là $y = s(x)$ với
$$ s(x) = c\,x(b - x), \qquad c > 0. $$ {#eq:arch-lever-parabola}
Tiếp tuyến tại $C$ có hệ số góc $-cb$, nên nó cắt trục $y$ tại $F = (0, cb^2)$. Phía trên điểm $x$, lát $MO$ của tam giác $CFA$ có độ dài $t(x) = cb(b - x)$, và lát $OP$ của mảnh có độ dài $s(x)$. Đỉnh là $B = (b/2, cb^2/4)$, và đường thẳng $CB$ cắt trục $y$ tại $K = (0, cb^2/2)$, trung điểm của $AF$. Khi đó $H = (-b, cb^2)$. Điểm giữa của $MO$ nằm trên $CK$, và khoảng cách ngang của nó tới $K$ bằng $x$. Khoảng cách ngang của $H$ tới $K$ bằng $b$.

::: proposition prop:arch-lever (Method, Mệnh đề 1, theo tọa độ) {lean="none: the lever is a physical argument, and the modern form is an equality of two integrals that the text proves by the fundamental theorem"}
Với mọi $x$ trong $[0, b]$, các lát cân bằng:
$$ b\, s(x) = x\, t(x). $$ {#eq:arch-lever-slices}
Vậy các mômen cân bằng, $b \int_0^b s(x)\,dx = \int_0^b x\, t(x)\,dx$. Mảnh có diện tích $cb^3/6$, bằng một phần ba tam giác $CFA$ và bằng bốn phần ba tam giác $ABC$.
:::

::: proof
Cả hai vế của @eq:arch-lever-slices đều bằng $cbx(b - x)$. Lấy tích phân cả hai vế trên $[0, b]$. Theo định lý cơ bản của giải tích (@thm:ftc-second),
$$ \int_0^b x\, t(x)\,dx = cb\Big(\frac{b^3}{2} - \frac{b^3}{3}\Big) = \frac{cb^4}{6}. $$
Vậy $\int_0^b s(x)\,dx = cb^3/6$. Tam giác $CFA$ có đáy $AF = cb^2$ và chiều cao $b$, nên diện tích của nó bằng $cb^3/2$. Tam giác $ABC$ có đáy $b$ và chiều cao $cb^2/4$, nên diện tích của nó bằng $cb^3/8$. Ta thấy $cb^3/6$ bằng một phần ba của $cb^3/2$ và bằng bốn phần ba của $cb^3/8$.
:::

Mômen $cb^4/6$ bằng diện tích $cb^3/2$ nhân với $b/3$, và $b/3$ là khoảng cách ngang của điểm $W$ tới $K$. Một phép trượt $(x, y) \mapsto (x, y + mx)$ giữ nguyên các diện tích và các đường thẳng đứng, và nó đưa trường hợp này về một dây cung có hệ số góc bất kỳ. Vậy việc dùng tọa độ không làm mất tính tổng quát.

## Hình cầu

Lời tựa của Sphere and Cylinder I lấy hình trụ có đáy là một hình tròn lớn của hình cầu và có chiều cao bằng đường kính. Hình trụ này [@heath1897, p. 1]

> “tự nó [*tức là* về dung tích] lớn gấp rưỡi hình cầu, và mặt của nó cũng [kể cả các đáy] lớn gấp rưỡi mặt của hình cầu.”

Mệnh đề 34 chứng minh rằng một hình cầu bằng bốn lần hình nón có đáy là một hình tròn lớn và có chiều cao bằng bán kính (p. 41). Theo cách nói hiện đại, đây là các công thức của @thm:cone-sphere-volume.

@fig:arch-sphere-cylinder cho thấy ba vật thể có bán kính $r$. Hình trụ có thể tích $2\pi r^3$ và hình cầu có thể tích $\frac43\pi r^3$. Hình nón có cùng đáy và cùng chiều cao có thể tích $\frac23\pi r^3$. Vậy hình cầu, hình trụ và hình nón tỉ lệ như $2 : 3 : 1$. Các diện tích mặt bằng $4\pi r^2$ và $2\pi r \cdot 2r + 2\pi r^2 = 6\pi r^2$.

::: figure fig:arch-sphere-cylinder {fig=f12-arch-sphere-cylinder width=0.35}
Một thiết diện qua trục: hình cầu bán kính $r$ trong hình trụ của nó, và hình nón có cùng đáy và cùng chiều cao.
:::

Method, Mệnh đề 2 tìm ra hình cầu bằng một đòn bẩy, như Mệnh đề 1 đã tìm ra mảnh (p. 18).

::: example ex:arch-sphere-lever (Hình cầu trên đòn bẩy)
Cho hình cầu có đường kính $AC = 2r$. Lấy hình nón có đỉnh $A$ và nửa góc ở đỉnh bằng $45^\circ$, và lấy hình trụ có trục $AC$ và bán kính $2r$. Đặt $H$ trên phần kéo dài của $CA$, với $AH = 2r$. Ở khoảng cách $x$ tới $A$, ba lát là các hình tròn có diện tích $\pi x(2r - x)$, $\pi x^2$ và $4\pi r^2$. Các lát của hình cầu và hình nón, khi chuyển tới $H$, cân bằng với lát của hình trụ ở nguyên chỗ của nó:
$$ 2r\,\big(\pi x(2r - x) + \pi x^2\big) = 4\pi r^2 x. $$
Lấy tích phân trên $[0, 2r]$. Vế trái cho $2r(V + \frac83\pi r^3)$, với $V$ là thể tích của hình cầu. Vế phải cho $8\pi r^4$. Vậy $V = 4\pi r^3 - \frac83\pi r^3 = \frac43\pi r^3$.
:::

## Netz, Saito và Tchernetska đọc được gì

Năm 2001, Netz, Saito và Tchernetska công bố một cách đọc mới của Method, Mệnh đề 14, về một phần của hình trụ bị một mặt phẳng cắt ra [@heath1912, p. 43]. Cách đọc này dựa vào ánh sáng tử ngoại và các ảnh số [@netzsaitotchernetska2001, p. 12]. Trên tờ 105r, Heiberg đã thấy một chỗ khuyết dài, và ông viết, theo bản dịch của họ, “Tôi không đoán điều gì đã được viết trong một chỗ khuyết dài như thế” (p. 12).

Theo cách đọc của họ, Archimedes lấy ba cặp nhóm đối tượng, mỗi nhóm có vô hạn đối tượng. Các đường thẳng trong một hình chữ nhật “bằng nhau về số lượng” với các tam giác trong một hình lăng trụ, và tương tự với hai cặp nữa (p. 25). Trong mỗi cặp, hình học ghép các đối tượng với nhau từng cái một. Các tác giả gọi điều này là “một cái gì đó khá giống một tương ứng một-một” (p. 25). Họ nói rằng Archimedes “bàn về các vô hạn thực sự gần như thể chúng có số” (p. 26).

Cách đọc này cần được xem xét cẩn thận, vì ba lý do.

1. Lập luận nằm trong chỗ khuyết mà Heiberg không đọc được. Bản dịch của Heath, làm từ văn bản của Heiberg, đặt phần lớn mệnh đề trong ngoặc vuông. Các dấu ngoặc này phần lớn đánh dấu những chỗ Heiberg khôi phục [@heath1912, p. 11].
2. Các tác giả viết “khá giống” và “gần như thể”. Họ không nói rằng Archimedes có một lý thuyết về các tập hợp vô hạn.
3. Các tác giả ngờ rằng “có thể không có chỗ nào khác được biết trong toán học Hy Lạp” dùng cụm từ này theo cách đó (p. 25). Vậy cách đọc dựa vào một đoạn văn duy nhất.

Vậy chúng tôi không nói rằng Archimedes đã đếm các tập hợp vô hạn, mà chỉ nói rằng ba học giả đã đọc một đoạn văn bị hư hại theo cách này.

## Ngôi mộ

Cicero kể rằng trong thời gian giữ chức quaestor, ông đã tìm thấy ngôi mộ của Archimedes, bị cây bụi và bụi gai mọc phủ kín, khi người dân Syracuse không biết gì về nó [@yonge1888, p. 186]. Ông nhớ những câu thơ nói rằng trên ngôi mộ có một hình cầu với một hình trụ. Ông nhận ra nó nhờ “một cột nhỏ nhô lên một chút trên các bụi gai, với hình một quả cầu và một hình trụ trên đó” (p. 187). Heath viết rằng khi đó Cicero là quaestor ở Sicilia [@heath1897, p. xviii]. Không nguồn nào mà chúng tôi đã mở cho biết năm. Câu chuyện là lời kể của Cicero.

## Phát biểu lại làm mất gì

Phát biểu lại thay “được tạo nên từ mọi đường thẳng song song” bằng một tích phân. Một đường thẳng không có bề rộng, và không tổng nào của các đường thẳng là một diện tích. Archimedes chỉ nói rằng lập luận không phải là một chứng minh; ông không nói vì sao. [[riemann-integral|Tích phân Riemann]] cộng các dải có bề rộng nhỏ và lấy một giới hạn. Vậy phát biểu lại chứng minh điều mà Archimedes đã nói rằng lập luận của ông không chứng minh.

Nó cũng che đi phần vật lý. Trong phát biểu lại, sự cân bằng của các lát là đẳng thức @eq:arch-lever-slices, và trọng tâm là một thương của hai tích phân. Với Archimedes, trọng tâm của tam giác là một kết quả trong Equilibrium of Planes của ông, tác phẩm mà Method viện dẫn (p. 17). Đòn bẩy là cách ông tìm ra số $\frac43$.

::: check chk:arch-method

1. Trong @prop:arch-lever, kiểm tra @eq:arch-lever-slices tại $x = b/2$ với $b = 2$ và $c = 1$.
2. Vì sao phát biểu lại không cần trọng tâm, và nó dùng gì thay vào đó?
3. Trong @ex:arch-sphere-lever, kiểm tra sự cân bằng của các lát tại $x = r$.
4. Những cụm từ nào trong bài báo của Netz, Saito và Tchernetska cho thấy họ không khẳng định một lý thuyết về các tập hợp vô hạn?
:::
