---
title: Tập mở, giới hạn và tính liên tục
source: content/N2-multivariable-calculus/02-open-sets-continuity/index.md
source_hash: "6c6361eb"
translator: agent
reviewed_by: ""
---

Một bản đồ thời tiết cho thấy áp suất không khí như một hàm hai biến, kinh độ và vĩ độ. Một người dự báo đọc bản đồ gần một điểm: nếu áp suất tại một thành phố cao, thì áp suất tại các thành phố quanh nó cũng cao. Đó là tính liên tục, và nó cần một khái niệm "quanh một điểm" trong mặt phẳng. Trên đường thẳng khái niệm đó là một khoảng $(a - r, a + r)$. Trong $\mathbb{R}^n$ nó là một hình cầu, tập các điểm có khoảng cách tới tâm nhỏ hơn $r$. @fig:top-open-closed cho thấy một hình cầu không có mép, một hình cầu có mép, và một tập không mở cũng không đóng.

::: figure fig:top-open-closed {fig=n2-open-closed width=0.95}
Ba tập của mặt phẳng. (a) Hình tròn mở $x^2 + y^2 < 1$: mép của nó, vẽ nét đứt, không thuộc về nó, và mỗi điểm của nó có một hình tròn nhỏ quanh nó nằm trong tập. (b) Hình tròn đóng $x^2 + y^2 \le 1$, có mép. (c) Hình tròn chỉ có nửa trên của mép: nó không mở cũng không đóng.
:::

Chương này chuyển tô pô của đường thẳng từ N1 sang $\mathbb{R}^n$. Các hình cầu cho các tập mở và tập đóng, và cùng với chúng là phần trong, bao đóng và biên của một tập. Các dãy điểm hội tụ khi mỗi tọa độ hội tụ, nên phần lớn các định lý về dãy của N1 được chuyển sang theo từng tọa độ. Định lý Bolzano-Weierstrass đúng trong $\mathbb{R}^n$, và nó cho các tập compact: theo định lý Heine-Borel, chúng là các tập đóng và bị chặn. Tiếp theo là giới hạn và tính liên tục của hàm nhiều biến, với một lời cảnh báo: một hàm có thể có giới hạn 0 dọc mỗi đường thẳng qua một điểm mà vẫn không có giới hạn tại đó. Hai định lý của N1 về hàm liên tục trên $[a, b]$ trở thành các định lý trên tập compact: một hàm liên tục có giá trị lớn nhất và liên tục đều trên đó. Chương kết thúc với các tập liên thông đường, nơi định lý giá trị trung gian đúng.

## Mục tiêu

Sau chương này bạn có thể:

- xác định một tập của $\mathbb{R}^n$ có mở, đóng, bị chặn hay compact không, và tìm phần trong, bao đóng và biên của nó;
- tính giới hạn của các dãy trong $\mathbb{R}^n$ theo từng tọa độ;
- chứng minh rằng một hàm nhiều biến liên tục, hoặc rằng một giới hạn không tồn tại, bằng hai đường tiến tới điểm;
- dùng định lý giá trị lớn nhất nhỏ nhất trên tập compact và định lý giá trị trung gian trên tập liên thông đường.

## Kiến thức cần có

Từ Chương 1 bạn cần chuẩn Euclid và khoảng cách (@def:euclidean-norm, @def:distance-rn), chặn của một tọa độ bởi chuẩn (@eq:rn-coordinate-bound), và sự tương đương của các chuẩn (@thm:norms-equivalent). Từ N1 bạn cần giới hạn của dãy (@def:sequence-limit), dãy con và định lý Bolzano-Weierstrass (@def:subsequence, @thm:bolzano-weierstrass), các khoảng lồng nhau (@prop:reals-nested-intervals), và dãy Cauchy (@thm:cauchy-criterion). Bạn cũng cần tính liên tục và tiêu chuẩn dãy (@def:continuous-at, @thm:sequential-criterion), và các định lý giá trị trung gian, giá trị lớn nhất nhỏ nhất và Heine-Cantor (@thm:intermediate-value, @thm:extreme-value, @thm:heine-cantor).
