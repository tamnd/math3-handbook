---
title: "Những nét chính của chứng minh"
source: content/A15-finite-group-theory/11-cfsg-classification/05-cfsg-outline.md
source_hash: "048f1277"
translator: agent
reviewed_by: ""
---

*Không điều gì trong mục này được chứng minh ở đây.* Mục này là một bản tường trình, và nó đúng vào ngày 28 tháng 12 năm 2026. Nguồn chính là một bài báo của Solomon [@solomon2001]. Cho những năm sau 2001, chúng tôi dùng các danh mục sách và những công trình được nêu tên dưới đây. Có những bản tường trình dài hơn của các thành viên của dự án [@gorenstein1983; @aschbacherlyonssmith2011; @solomon2018].

Cho $G$ là một phản ví dụ có cấp nhỏ nhất cho @thm:cfsg-classification. Vậy $G$ là một nhóm đơn không abel không nằm trong danh sách, và mọi nhóm con thực sự của nó đều đã biết theo nghĩa của Mục 11.2. Chứng minh xét các *nhóm con 2-địa phương* của $G$, tức là các chuẩn hóa tử của những 2-nhóm con không tầm thường của nó (Mục 5.4). Từ các nhóm con ấy, nó nhận ra $G$ là một nhóm trong danh sách, và đây là một mâu thuẫn.

## Ba phép chia

*Cấp lẻ hay cấp chẵn.* Nếu $|G|$ lẻ, thì $G$ giải được theo định lý cấp lẻ năm 1963 (Mục 6.8), và đây là một mâu thuẫn. Vậy $G$ chứa các phép đối hợp. Mọi chứng minh đã biết đều bắt đầu bằng định lý này.

*2-hạng nhỏ hay lớn.* *2-hạng (2-rank)* của $G$ là số $r$ lớn nhất sao cho $G$ có một nhóm con đẳng cấu với $(\mathbb{Z}/2)^r$. Nếu 2-hạng là 1, thì một 2-nhóm con Sylow là một nhóm cyclic hoặc một nhóm quaternion suy rộng (@thm:pgrp-unique-subgroup). Với một nhóm đơn không abel, cả hai đều không thể xảy ra (@cor:tnsf-smallest-prime và Mục 6.8). Đến năm 1969, các nhóm có 2-hạng 2 đã được phân loại xong, và các bài báo chính được in vào các năm 1970 và 1973. Đó là một số nhóm nhất định trong các nhóm $\mathrm{PSL}_2(q)$, $\mathrm{PSL}_3(q)$ và $\mathrm{PSU}_3(q)$, cùng các nhóm $A_7$ và $M_{11}$. Trường hợp này được tách riêng, vì các công cụ chính cần nhiều phép đối hợp giao hoán với nhau hơn.

*Hai loại tâm hóa tử.* Với các nhóm có 2-hạng lớn, còn một phép chia nữa. Với một nhóm $H$, cho $O_{2'}(H)$ là nhóm con chuẩn tắc cấp lẻ lớn nhất của nó. Hãy nhớ lại từ Mục 7.5 rằng một thành phần của $H$ là một nhóm con á chuẩn tắc tựa đơn, và rằng $F^*(H)$ được sinh bởi nhóm con Fitting và các thành phần.

::: definition def:cfsg-types (Kiểu thành phần và kiểu đặc số 2) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm hữu hạn cấp chẵn.

1. $G$ là một **nhóm kiểu thành phần** nếu nó có một phép đối hợp $z$ sao cho $C_G(z)/O_{2'}(C_G(z))$ có một thành phần.
2. $G$ là một **nhóm kiểu đặc số 2** nếu $F^*(H)$ là một 2-nhóm với mỗi nhóm con 2-địa phương $H$ của $G$.
:::

::: example ex:cfsg-types (Mỗi kiểu một nhóm)
Cho $G = A_5$. Mỗi 2-nhóm con không tầm thường có cấp 2 hoặc 4. Chuẩn hóa tử của nó là $V_4$ hoặc $A_4$, và $F^*(A_4) = V_4$. Vậy $A_5$ là một nhóm kiểu đặc số 2.

Cho $G = A_n$ với $n \ge 9$, và cho $z = (1\ 2)(3\ 4)$. Một phần tử giao hoán với $z$ biến tập $\{1, 2, 3, 4\}$ thành chính nó. Vậy $C_G(z)$ có một nhóm con chuẩn tắc $A_{n-4}$ trên các chữ cái $5, \dots, n$. Nó là nhóm đơn, vì $n - 4 \ge 5$. Ảnh của nó trong thương theo $O_{2'}(C_G(z))$ là một thành phần. Vậy $A_n$ là một nhóm kiểu thành phần.
:::

Nói chung, các nhóm kiểu Lie trên một trường có cấp lẻ phần lớn thuộc kiểu thành phần. Các nhóm kiểu Lie trên một trường đặc số 2 thuộc kiểu đặc số 2, theo một định lý của Borel và Tits [@solomon2001]. Phép chia này là một cách để nhìn từ bên trong một nhóm chưa biết mà tìm ra nó thuộc về số nguyên tố nào.

@fig:cfsg-outline cho thấy các phép chia này và các phần của nửa thứ hai.

::: figure fig:cfsg-outline {fig=a15-cfsg-outline width=0.98}
Phép chia chứng minh thứ nhất thành các trường hợp, cho một phản ví dụ $G$ có cấp nhỏ nhất. Mỗi hộp ở bên phải là một trường hợp kết thúc bằng một mâu thuẫn, kèm theo các tên người và năm mà công trình chính được in. Số $e(G)$ được giải thích trong bài.
:::

## Chứng minh thứ nhất

*Kiểu thành phần.* Năm 1975, Aschbacher cho in định lý thành phần của ông. Nó nói rằng, trừ một số ít ngoại lệ, có một phép đối hợp nào đó mà tâm hóa tử có một thành phần lớn $K$ kiểm soát phần còn lại. Vì $K$ đã biết, ta có thể đi qua danh sách mọi $K$, và với mỗi $K$ tìm nhóm $G$. Để làm việc này, ông cần biết rằng các nhóm con $O_{2'}(C_G(z))$ không gây hại. Điều đó được nhiều tác giả chứng minh, cho đến năm 1979. Công việc về nửa này kết thúc vào khoảng năm 1981 [@solomon2001].

*Kiểu đặc số 2.* Ở đây các tâm hóa tử của các phép đối hợp nói lên ít điều, và người ta dùng các phần tử có cấp là một số nguyên tố lẻ $p$. Cho $e(G)$ là số $r$ lớn nhất mà với nó, một nhóm con 2-địa phương nào đó của $G$ chứa $(\mathbb{Z}/p)^r$ với một số nguyên tố lẻ $p$ nào đó.

::: definition def:cfsg-quasithin (Nhóm tựa mảnh) {lean="none: không có trong Mathlib"}
Một **nhóm tựa mảnh** (quasithin group) là một nhóm hữu hạn $G$ kiểu đặc số 2 với $e(G) \le 2$.
:::

Nếu $G$ là nhóm kiểu Lie trên một trường có $2^a$ phần tử, thì $e(G)$ tăng theo cỡ của các ma trận. Vậy các nhóm tựa mảnh là các nhóm ma trận nhỏ. Trường hợp $e(G) \ge 4$ nằm trong một tập sách của Gorenstein và Lyons được in năm 1983. Aschbacher xét $e(G) = 3$ trong hai bài báo năm 1981 và 1983. Mỗi lần đều còn lại một vài cấu hình, và các bài báo khác đã hoàn tất chúng [@solomon2001].

*Nhóm tựa mảnh.* Mason làm việc về trường hợp này và viết một bản đánh máy dài khoảng 800 trang. Năm 1981, Gorenstein khẳng định rằng chứng minh đã đầy đủ. Đến cuối năm 1983, mọi bài báo khác đã được in. Bản đánh máy ấy không bao giờ được công bố, và vào khoảng năm 1989 Aschbacher nhận thấy rằng nó không đầy đủ. Trong nhiều năm, đây là một lỗ hổng thật sự trong chứng minh. Aschbacher và Smith bắt đầu lại vào năm 1996. Hai tập sách của họ ra mắt năm 2004 [@aschbachersmith2004], và cùng năm đó Aschbacher viết một bản tường trình về tình trạng của sự phân loại [@aschbacher2004]. Định nghĩa ở đó rộng hơn định nghĩa của ta một chút.

Một chỗ bỏ sót nhỏ hơn được tìm ra sau đó. Một trường hợp của một thành phần liên quan đến $M_{12}$ hoặc $M_{22}$ chưa được xét đầy đủ. Harada và Solomon khép lại nó vào năm 2008 [@haradasolomon2008].

*Tình trạng của chứng minh thứ nhất.* Không một văn bản duy nhất nào chứa nó. Theo phép đếm ước chừng của Gorenstein, nó chiếm khoảng 15000 trang tạp chí [@solomon2001]. Vào ngày của bản tường trình này, chúng tôi không biết lỗ hổng nào còn để ngỏ. Một chứng minh dài như thế chắc chắn có những lỗi cục bộ. Những lỗi mà chúng tôi biết đều đã được sửa. Người đọc nào không muốn phụ thuộc vào điều này có thể tìm cụm từ "theo định lý phân loại". Chúng tôi viết cụm từ đó trong phát biểu hoặc trong chứng minh.

@fig:cfsg-timeline có các mốc thời gian chính của chương này. Trong hình có hai nhóm họ: các họ trong cuốn sách năm 1901 của Dickson [@dickson1901] và các họ trong bài báo năm 1955 của Chevalley [@chevalley1955c]. Chương trình năm 1972 là một kế hoạch gồm 16 bước, mà Gorenstein thông báo tại một hội nghị ở Chicago [@solomon2001].

::: figure fig:cfsg-timeline {fig=a15-cfsg-timeline width=0.98}
Các mốc thời gian từ 1861 đến 2023. Phía trên đường: các nhóm đơn được tìm ra. Phía dưới đường: các bước của chứng minh. Thang thời gian được giãn ra sau năm 1950, vì phần lớn các mốc nằm ở đó.
:::

## Chứng minh thứ hai

Vào khoảng năm 1981, Gorenstein và Lyons bắt đầu viết một chứng minh mới, và Solomon tham gia cùng họ vào năm 1982. Chứng minh này dùng giả thiết về phản ví dụ nhỏ nhất ngay từ đầu. Theo kế hoạch, nó sẽ nằm trong một bộ sách gồm nhiều tập với khoảng 5000 trang [@solomon2001]. Bộ sách thừa nhận một số định lý từ bên ngoài: định lý cấp lẻ, các tập sách của Aschbacher và Smith về nhóm tựa mảnh, và các sự kiện cơ bản về các nhóm sporadic. Bộ sách bắt đầu năm 1994 [@gorenstein1994].

| Tập số | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Năm | 1994 | 1996 | 1998 | 1999 | 2002 | 2005 | 2018 | 2018 | 2021 | 2023 |

Các tác giả là Gorenstein, Lyons và Solomon, và từ Tập số 9 trở đi còn có Capdeboscq. Tập số 10 là tập cuối cùng mà chúng tôi tìm thấy trong các danh mục vào ngày 28 tháng 12 năm 2026 [@gorenstein2018; @capdeboscq2023]. Bộ sách chưa đầy đủ, nên chứng minh thứ hai chưa hoàn thành.

## Những con đường khác

*Hệ fusion.* Nhiều lập luận về các nhóm con 2-địa phương chỉ dùng hệ fusion của một 2-nhóm con Sylow (Mục 5.8). Aschbacher đề nghị trước hết phân loại các hệ fusion đơn kiểu thành phần cho số nguyên tố 2, rồi sau đó trở lại với các nhóm. Trong một hệ fusion, các nhóm con $O_{2'}(C_G(z))$ không tồn tại, nên một trong những phần khó nhất của chứng minh thứ nhất mất đi [@aschbacher2011].

*Nhóm kiểu đặc số $p$.* Meierfrankenfeld, Stellmacher, Stroth và những người khác nghiên cứu các nhóm mà nhìn từ bên trong thì giống như các nhóm kiểu Lie trong đặc số $p$. Họ làm việc với một cặp nhóm con $p$-địa phương chứa cùng một $p$-nhóm con Sylow. Điều này có thể thay thế phần về kiểu đặc số 2 [@solomon2001].

*Chứng minh hình thức.* Định lý cấp lẻ được trợ lý chứng minh Coq kiểm tra năm 2012 [@gonthier2013]. Với toàn bộ sự phân loại, có một tuyên bố. Tháng 10 năm 2026, công ty Axiom công khai một chứng minh cho Lean 4, do các chương trình máy tính của công ty viết ra. Nó chủ yếu đi theo chứng minh thứ nhất [@axiom2026]. Theo các tác giả, nó đầy đủ và chỉ dùng các tiên đề thông thường của Lean. Họ cũng báo rằng có một bước sai trong một chứng minh đã in, và họ đưa ra một lập luận mới cho bước đó. Chúng tôi đã đọc phần mô tả và phát biểu cuối cùng của nó, và chúng tôi không chạy nó. Vào ngày của bản tường trình này, chúng tôi không tìm thấy một sự kiểm tra độc lập nào đối với nó.

::: check chk:cfsg-outline
1. Cho $G$ là một nhóm đơn có 2-hạng ít nhất là 3, trong đó không tâm hóa tử $C_G(z)$ nào của một phép đối hợp có một thành phần modulo $O_{2'}(C_G(z))$. Nửa nào của chứng minh xét nó?
2. $A_{10}$ có phải là một nhóm kiểu đặc số 2 không? Hãy xét nhóm con 2-địa phương $N_G(\langle z \rangle)$ với $z = (1\ 2)(3\ 4)$.
3. Hãy nêu tên một kết quả mà chứng minh thứ hai lấy từ bên ngoài bộ sách của chính nó.
:::
