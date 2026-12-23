---
title: "Bổ đề đếm và bổ đề xóa bỏ"
source: content/D7-extremal-combinatorics/05-counting-removal/index.md
source_hash: "372df747"
translator: agent
reviewed_by: ""
---

Lấy $n$ điểm và chọn một số bộ ba trong chúng, sao cho không có 6 điểm nào chứa 3 bộ ba đã chọn. Bạn có thể chọn bao nhiêu bộ ba? Trên 6 điểm bạn có thể chọn 2 bộ ba, và trên 9 điểm bạn có thể chọn 6 bộ ba. @fig:rmvl-opening cho thấy một hệ gồm 36 bộ ba trên 27 điểm, với bốn bộ ba vẽ bằng nét đậm.

::: figure fig:rmvl-opening {fig=d7-rmvl-opening width=0.8}
Một hệ gồm 36 bộ ba trên 27 điểm. Các điểm đứng thành ba cột, và mỗi cột có các thặng dư từ 0 đến 8 modulo 9. Với mỗi thặng dư $x$ và mỗi $a$ trong tập $\{1, 2, 4, 5\}$, có một bộ ba: $x$ ở cột thứ nhất, $x + a$ ở cột thứ hai, $x + 2a$ ở cột thứ ba. Trong hình, bốn bộ ba với $x = 0$ là các đường đậm, và 32 bộ ba còn lại là các đường mảnh.
:::

Điều kiện này trông có vẻ yếu, vì nó chỉ nói về 6 điểm mỗi lần. Vì vậy ta có thể hy vọng có một hệ với $\frac{n^2}{1000}$ bộ ba cho mỗi $n$ lớn. Không có hệ nào như vậy. Khi $n$ lớn, số bộ ba nhỏ hơn mọi tỉ lệ cố định của $n^2$. Mặt khác, nó có thể lớn hơn $n^{1.99}$. Không có phép đếm ngắn nào chứng minh được một cận trên kỳ lạ như thế.

Chứng minh đi qua một đồ thị trong đó mỗi cạnh nằm trong đúng một tam giác. Một đồ thị như vậy có ít tam giác. Bổ đề xóa bỏ tam giác nói rằng nếu có ít tam giác thì ta có thể phá hủy hết chúng bằng cách xóa ít cạnh. Điều này nghe như hiển nhiên, nhưng đó là một mệnh đề sâu sắc. Ở đây “ít tam giác” nghĩa là một tỉ lệ nhỏ của $n^3$, và con số này có thể lớn hơn rất nhiều so với số tất cả các cạnh. Chứng minh dùng bổ đề chính quy Szemerédi trong Chương 4.

Cũng theo cách này, ta chứng minh rằng một tập dày các số nguyên chứa ba số hạng lập thành cấp số cộng. Chương này còn chứng minh lại định lý Erdős-Stone, tìm giá trị chính xác của $\operatorname{ex}(n, C_5)$ với $n$ lớn, và kiểm tra một đồ thị khổng lồ bằng một số lượng câu hỏi cố định.

## Mục tiêu

Học xong chương này, bạn có thể:

- đếm các tam giác, và các bản sao của một đồ thị cố định bất kỳ, trong các cặp chính quy;
- chứng minh bổ đề xóa bỏ tam giác và bổ đề xóa bỏ cho mỗi đồ thị $H$;
- chuyển đổi giữa các hệ các bộ ba, các tập không chứa cấp số cộng, và các đồ thị trong đó mỗi cạnh nằm trong đúng một tam giác;
- chứng minh rằng các tập con dày của lưới chứa góc, và suy ra định lý Roth;
- chứng minh định lý ổn định cho mỗi đồ thị bị cấm;
- xác định xem một đồ thị có cạnh tới hạn hay không, và tìm số cực trị của nó với $n$ lớn;
- thiết kế một phép kiểm tra cho một tính chất của đồ thị mà chỉ xem một số lượng đỉnh không đổi, và tìm xác suất sai lầm của nó;
- tính các tập lớn nhất không chứa cấp số cộng và các tập lớn nhất không chứa góc trong các trường hợp nhỏ.

## Kiến thức cần có

Từ Chương 4, bạn cần [[edge-density|mật độ cạnh]] $d(A, B)$, [[epsilon-regular-pair|các cặp chính quy]] (@def:szrl-regular-pair, @lem:szrl-degrees) và [[szemeredi-regularity-lemma|bổ đề chính quy]] với các phần bằng nhau (@thm:szrl-equitable). Bạn cũng cần [[reduced-graph|đồ thị rút gọn]] (@prop:szrl-cleaning). Từ Chương 1, bạn cần [[turan-stability-theorem|định lý ổn định]] cho các clique (@thm:tstb-stability). Từ Chương 2, bạn cần các đồ thị thổi phồng (@def:esst-blowup) và định lý về các siêu đồ thị $k$-phần đầy đủ (@cor:esst-partite-zero). Từ D3, bạn cần định lý Turán (@thm:tur-turan) và [[turan-graph|đồ thị Turán]] $T_r(n)$ với $t_r(n)$ cạnh của nó (@prop:tur-edge-count). Từ D4, ta dùng bất đẳng thức hiệu bị chặn (@thm:expo-bounded-differences) ở một chỗ.

Như trước đây, mọi đồ thị đều hữu hạn, không có khuyên và không có cạnh bội. Một đồ thị không chứa $H$ nếu nó không có đồ thị con nào đẳng cấu với $H$, dù cảm sinh hay không. Một *bản sao* của $H$ trong $G$ là một đồ thị con của $G$ đẳng cấu với $H$. Số đỉnh và số cạnh của $H$ là $v(H)$ và $e(H)$.
