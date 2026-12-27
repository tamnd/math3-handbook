---
title: Các phép biến đổi của mặt phẳng
source: content/S12-geometry-and-transformations/04-slides-flips-turns/01-mov-moves.md
source_hash: "2df0fbf4"
translator: agent
reviewed_by: ""
---

Trong S7, Chương 4, bạn đã gấp một hình vẽ theo một đường thẳng, và bạn đã xoay một bản can của một hình quanh một điểm. Mỗi lần như vậy, bạn chỉ nhìn vào hình đó. Bây giờ ta nhìn vào cả trang giấy. Hãy can một tam giác $ABC$ và một điểm $P$ nằm ngoài nó lên một tờ giấy can, và cắm một chiếc ghim xuyên qua tờ giấy tại một điểm $O$. Hãy xoay tờ giấy quanh chiếc ghim, như trong @fig:mov-tracing. Mọi điểm của bản can đều di chuyển, chứ không chỉ các đỉnh của tam giác. Điểm $P$ cũng di chuyển, còn chiếc ghim $O$ vẫn ở nguyên chỗ.

::: figure fig:mov-tracing {fig=s12-mov-tracing width=0.9}
Một phép biến đổi của cả trang giấy. Trong (a), một tam giác $ABC$ và một điểm $P$ được can lên một tờ giấy được giữ bằng một chiếc ghim tại $O$. Trong (b), tờ giấy được xoay quanh chiếc ghim. Mỗi điểm được can rơi vào một điểm mới của trang giấy, và $O$ không di chuyển.
:::

## Một quy tắc cho mọi điểm

Một lần dịch chuyển tờ giấy can cho ta một quy tắc: với mỗi điểm $P$ của trang giấy, nó cho biết bản can của $P$ rơi vào đâu.

::: definition def:mov-transformation (Phép biến hình, ảnh)
Một **phép biến hình** của mặt phẳng là một quy tắc cho, với mỗi điểm $P$ của mặt phẳng, đúng một điểm $P'$ của mặt phẳng. Điểm $P'$ là **ảnh của một điểm** $P$. Ta viết $P \mapsto P'$ và nói “$P$ đi tới $P'$”. Ảnh của một hình là hình tạo bởi ảnh của tất cả các điểm của nó.
:::

Ta cũng gọi một phép biến hình là một phép biến đổi. Dấu nhỏ trong $P'$ được đọc là “$P$ phẩy”. Nó gọi tên ảnh của $P$, nên $A'$ là ảnh của $A$ và $B'$ là ảnh của $B$. Một phép biến đổi có thể để một điểm ở nguyên chỗ. Khi đó $P' = P$, và ta nói rằng $P$ là điểm bất động. Trong @fig:mov-tracing, chiếc ghim $O$ là điểm bất động.

Một phép biến đổi trên tọa độ là một quy tắc cho các tọa độ. Chẳng hạn, quy tắc $(x, y) \mapsto (x + 3, y)$ đưa mỗi điểm sang phải 3 đơn vị. Điểm $(1, 2)$ đi tới $(4, 2)$, và điểm $(-5, 0)$ đi tới $(-2, 0)$.

## Phép dời hình

Giấy can không bị giãn. Nếu hai điểm của bản can cách nhau 3 cm, thì ảnh của chúng cũng cách nhau 3 cm.

::: definition def:mov-rigid (Phép dời hình)
Một phép biến đổi là một **phép dời hình** khi nó giữ nguyên khoảng cách giữa hai điểm bất kỳ. Nghĩa là, với mọi điểm $P$ và $Q$, khoảng cách từ $P'$ đến $Q'$ bằng khoảng cách từ $P$ đến $Q$. Nói gọn, $P'Q' = PQ$.
:::

Không phải phép biến đổi nào cũng là phép dời hình. Quy tắc $(x, y) \mapsto (2x, y)$ kéo mặt phẳng ra gấp đôi chiều rộng. Trong @fig:mov-not-rigid, nó biến một hình vuông có cạnh 2 thành một hình chữ nhật có các cạnh 4 và 2. Cạnh $AB$ dài gấp đôi, còn cạnh $AD$ giữ nguyên độ dài. Đường chéo $AC$ tạo với $AB$ một góc $45^\circ$, nhưng ảnh $A'C'$ của nó tạo với $A'B'$ một góc nhỏ hơn. Phép biến đổi này làm thay đổi độ dài và góc, nên nó không phải là phép dời hình.

::: figure fig:mov-not-rigid {fig=s12-mov-not-rigid width=0.8}
Quy tắc $(x, y) \mapsto (2x, y)$ không phải là phép dời hình. Trong (a), một hình vuông $ABCD$ có cạnh 2. Trong (b), ảnh của nó, một hình chữ nhật có các cạnh 4 và 2. Cạnh $AB$ và đường chéo $AC$ thay đổi độ dài.
:::

Chương này nghiên cứu ba loại phép dời hình: phép trượt, phép lật và phép quay. Trên giấy, bạn thực hiện chúng bằng một bản can. Một phép trượt dời bản can dọc theo trang giấy mà không xoay. Một phép lật lật úp bản can lại, mặt xuống dưới. Một phép quay giữ một điểm bằng một chiếc ghim và xoay bản can quanh điểm đó. Ta lấy một sự kiện về chúng làm điểm xuất phát.

::: proposition prop:mov-basic (Sự kiện cơ bản về các phép biến đổi)
Phép trượt, phép lật và phép quay là các phép dời hình. Chúng cũng giữ nguyên số đo của mọi góc: nếu một phép biến đổi biến $A$, $B$, $C$ thành $A'$, $B'$, $C'$, thì góc $A'B'C'$ có cùng số đo với góc $ABC$.
:::

Ta không chứng minh sự kiện này. Đó là điều mà một bản can cho thấy: bản can có cùng các độ dài và các góc như trang giấy bên dưới nó, dù ta đặt nó ở đâu. Trong S16, bạn xây dựng hình học từ một danh sách ngắn các tiên đề. Ở đó một tiên đề về tam giác, trường hợp bằng nhau cạnh-góc-cạnh (SAS), thay cho sự kiện này. Trong chương này, ta dùng nó để chứng minh các sự kiện khác.

::: example ex:mov-fixed (Những điểm nào đứng yên?)
Tìm các điểm bất động của phép biến đổi $(x, y) \mapsto (x, -y)$.

Bước 1. Một điểm $(x, y)$ là điểm bất động khi $(x, -y) = (x, y)$, tức là khi $-y = y$.

Bước 2. Phương trình $-y = y$ cho $2y = 0$, nên $y = 0$. Số $x$ có thể là số bất kỳ.

Bước 3. Các điểm bất động là các điểm $(x, 0)$: tất cả các điểm của trục $x$, và không có điểm nào khác.
:::

::: pitfall pit:mov-whole-plane (Một phép biến đổi dời cả mặt phẳng)
Một bạn học sinh nói: “Phép quay dời tam giác, nên điểm $P$ nằm ngoài tam giác vẫn ở nguyên chỗ.” Điều này không đúng. Một phép biến đổi là một quy tắc cho mọi điểm của mặt phẳng, giống như cả tờ giấy can di chuyển trong @fig:mov-tracing. Chỉ những điểm mà quy tắc giữ cố định mới ở nguyên chỗ.
:::

::: check chk:mov-moves
1. Một phép biến đổi biến $A$ thành $A'$. Dấu trong $A'$ cho bạn biết điều gì?
2. Phép biến đổi $(x, y) \mapsto (x - 2, y + 1)$ biến $(3, 3)$ thành điểm nào? Điểm nào đi tới $(0, 0)$?
3. Phép biến đổi $(x, y) \mapsto (x, 3y)$ có phải là một phép dời hình không? Hãy kiểm tra với các điểm $(0, 0)$ và $(0, 1)$.
4. Tìm các điểm bất động của phép biến đổi $(x, y) \mapsto (-x, y)$.
:::
