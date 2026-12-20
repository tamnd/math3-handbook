---
title: "Những gì phân cụm không làm được"
source: content/C5-data-analysis/07-k-means/07-kmc-limits.md
source_hash: "630de854"
translator: agent
reviewed_by: ""
---

@sec:kmc-opening đã nói rằng phân cụm không có câu trả lời đúng. Kleinberg biến điều này thành một định lý [@kleinberg2002].

## Định lý bất khả của Kleinberg

Cho $S$ là một tập gồm $n \ge 2$ điểm. Một hàm khoảng cách trên $S$ gán cho mỗi cặp $i \ne j$ một số $d(i, j) = d(j, i) > 0$, với $d(i, i) = 0$. Nó không cần thỏa mãn bất đẳng thức tam giác. Một hàm phân cụm $f$ ánh xạ mỗi hàm khoảng cách $d$ trên $S$ thành một phân hoạch $f(d)$ của $S$. Kleinberg đòi hỏi ba tính chất.

1. Bất biến theo thang đo: $f(\alpha d) = f(d)$ với mỗi $d$ và mỗi $\alpha > 0$. Đơn vị của khoảng cách không quan trọng.
2. Tính phong phú: mỗi phân hoạch của $S$ là $f(d)$ với một $d$ nào đó. Không phân hoạch nào bị loại trừ từ trước, kể cả số cụm.
3. Tính nhất quán: cho $\Gamma = f(d)$, và cho $d'$ có $d'(i, j) \le d(i, j)$ với $i$ và $j$ trong cùng một cụm của $\Gamma$, và $d'(i, j) \ge d(i, j)$ với $i$ và $j$ ở hai cụm khác nhau. Khi đó $f(d') = \Gamma$. Làm các cụm chặt hơn và đẩy chúng ra xa nhau không làm chúng thay đổi.

::: theorem thm:kmc-kleinberg (Kleinberg)
Với $n \ge 2$, không có hàm phân cụm nào trên một tập $n$ điểm vừa bất biến theo thang đo, vừa phong phú, vừa nhất quán.
:::

Ta phát biểu định lý mà không chứng minh, và @exr:kmc-kleinberg đi theo chứng minh. Kleinberg dùng liên kết đơn với ba quy tắc dừng gộp để chỉ ra rằng mỗi hai trong ba tính chất có thể cùng đúng. Dừng ở $k$ cụm cho bất biến theo thang đo và tính nhất quán, nhưng không cho tính phong phú, vì số cụm cố định. Chỉ gộp các cặp gần hơn một $r$ cố định cho tính phong phú và tính nhất quán, nhưng không cho bất biến theo thang đo. Chỉ gộp các cặp gần hơn $\alpha$ lần khoảng cách lớn nhất cho bất biến theo thang đo và tính phong phú, nhưng không cho tính nhất quán.

Vậy mỗi phương pháp từ bỏ một tính chất. k-means với $k$ cố định không phong phú, và Kleinberg còn chỉ ra rằng nói chung nó không nhất quán: đẩy các cụm ra xa nhau có thể làm thay đổi phân hoạch tốt nhất.

## k-means muốn các cụm tròn

Thiên lệch của k-means suy ra từ @prop:kmc-voronoi. Một phân hoạch tối ưu là phân hoạch Voronoi của các trung bình của nó, nên các cụm được ngăn cách bởi các siêu phẳng, và mỗi cụm nằm trong một ô lồi. Các cụm quấn quanh nhau không thể xuất hiện. @fig:kmc-rings cho thấy hai vành, mỗi vành 150 điểm, quanh cùng một tâm. k-means với $k = 2$ cắt mặt phẳng bằng một đường thẳng qua tâm, và mỗi cụm lấy một nửa của mỗi vành.

::: figure fig:kmc-rings {fig=c5-kmc-rings width=0.95}
Hai vành, mỗi vành 150 điểm, bán kính 1 và 3, với nhiễu chuẩn độ lệch chuẩn 0.1 theo bán kính. Trái: k-means với $k = 2$ (tốt nhất trong 20 lần chạy) chia mặt phẳng thành nửa trái và nửa phải, và hai tâm của nó là các chấm lớn. Chỉ số Rand hiệu chỉnh so với các vành là $-0.0012$. Phải: liên kết đơn cắt ở hai cụm tìm ra hai vành, với chỉ số 1.
:::

Đây không phải là một thất bại của phép tìm kiếm. Hai nửa có $W = 1005.77$, và hai vành có $W$ lớn hơn, vì vành ngoài có độ phân tán lớn quanh trung bình của nó. Vậy chính bài toán k-means ưa hai nửa hơn. Liên kết đơn tìm ra các vành, vì cạnh dài nhất của cây khung nhỏ nhất, dài 1.4506, nối hai vành, và cạnh dài tiếp theo là 0.5145. Nhưng liên kết đơn sẽ thất bại với hai vành được nối bởi vài điểm, do hiện tượng xâu chuỗi của @sec:kmc-hierarchical. Phép kiểm thử `TestRings` kiểm tra các số này.

Tổng bình phương có một thiên lệch thứ hai. Nó tính mỗi điểm như nhau, nên một nhóm lớn có độ phân tán lớn phải trả nhiều hơn hẳn một nhóm nhỏ và chặt. Khi các nhóm khác nhau nhiều về kích thước hay độ phân tán, k-means thường tách nhóm lớn và gộp nhóm nhỏ vào một phần của nó. Các nhóm thuôn dài thất bại theo cùng cách, như các dải của @fig:kmc-linkage đã cho thấy với liên kết Ward.

Chương 8 của tập này khớp một hỗn hợp các phân phối chuẩn, trong đó mỗi cụm có kích thước, trung bình và hiệp phương sai riêng. Thuật toán Lloyd là giới hạn của nó khi mọi hiệp phương sai đều là $\sigma^2 I$ với cùng một $\sigma$ nhỏ. Chương 9 phân cụm các điểm bằng các vectơ riêng của một đồ thị các láng giềng gần, và nó tìm ra các vành.

::: check chk:kmc-limits
1. Chứng minh rằng dừng liên kết đơn ở $k$ cụm là bất biến theo thang đo.
2. Một phân hoạch từ k-means có thể có hai cụm có bao lồi chồng lên nhau không? Dùng @prop:kmc-voronoi cho một phân hoạch tối ưu.
3. Vì sao một $k$ cố định làm một hàm phân cụm không phong phú khi $n \ge 2$?
:::
