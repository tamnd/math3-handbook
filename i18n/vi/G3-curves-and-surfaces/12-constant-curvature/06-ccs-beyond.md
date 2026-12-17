---
title: "Vượt qua định lý Hilbert"
source: content/G3-curves-and-surfaces/12-constant-curvature/06-ccs-beyond.md
source_hash: "72fba38d"
translator: agent
reviewed_by: ""
---

Định lý Hilbert để lại hai câu hỏi. Điều gì xảy ra nếu độ cong âm nhưng không hằng, và điều gì xảy ra nếu mặt kém trơn hơn? Mục này phát biểu câu trả lời của Efimov và của Nash và Kuiper, và nêu tên một kết quả gần đây về các dữ liệu xác định một mặt compact.

## Định lý Efimov

Mặt dây xích và mặt đinh ốc là đầy đủ, vì chúng là các tập con đóng của $\mathbb{R}^3$, và chúng có $K < 0$ tại mỗi điểm. Trên mặt dây xích $\big( \cosh v\cos u, \ \cosh v\sin u, \ v \big)$ độ cong là $K = -1/\cosh^4 v$, tiến tới $0$ khi đi xa chỗ eo. Efimov chứng minh vào năm 1964 rằng điều này là cần thiết [@efimov1964].

::: theorem thm:ccs-efimov (Efimov)
Không có mặt chính quy đầy đủ nào trong $\mathbb{R}^3$ có $K \le -\delta$ tại mỗi điểm, với một hằng số $\delta > 0$.
:::

Chứng minh dài, và nó không dùng phương trình sine-Gordon, phương trình này cần độ cong hằng. Nó đúng cho các mặt thuộc lớp $C^2$. Vậy một mặt đầy đủ có độ cong âm phải có $\inf K = 0$ hoặc phải không là một mặt chính quy ở đâu đó.

## Phép nhúng đẳng cự

Mặt phẳng hyperbolic tồn tại như một mặt trừu tượng, và định lý Hilbert nói rằng nó không tồn tại như một mặt chính quy trong không gian. Câu hỏi đằng sau cả hai định lý là khi nào một mặt trừu tượng đặt vừa được vào không gian.

Cho $S$ là một mặt trừu tượng. Một **phép nhúng đẳng cự của mặt** $S$ vào $\mathbb{R}^3$ là một ánh xạ $\mathbf{f} \colon S \to \mathbb{R}^3$ thuộc lớp $C^1$, là đơn ánh và là một phép đồng phôi lên ảnh của nó, và có vi phân bảo toàn dạng cơ bản thứ nhất. Vậy $\langle d\mathbf{f}_q\mathbf{a}, d\mathbf{f}_q\mathbf{b} \rangle = \langle \mathbf{a}, \mathbf{b} \rangle_q$ với mọi vectơ tiếp xúc $\mathbf{a}$ và $\mathbf{b}$ tại mỗi điểm $q$. Khi đó $\mathbf{f}$ bảo toàn độ dài của mọi đường cong. Một ánh xạ là [co ngắn]{.idx} khi nó không làm đường cong nào dài ra. Các định lý của Hilbert và Efimov nói về các ánh xạ thuộc lớp $C^2$, có dạng cơ bản thứ hai và độ cong Gauss. Với các ánh xạ thuộc lớp $C^1$ câu trả lời khác.

::: theorem thm:ccs-nash-kuiper (Nash và Kuiper)
Cho $S$ là một mặt trừu tượng compact, và cho $\mathbf{f}_0 \colon S \to \mathbb{R}^3$ là một phép nhúng co ngắn trơn. Khi đó với mỗi $\varepsilon > 0$ có một phép nhúng đẳng cự $\mathbf{f} \colon S \to \mathbb{R}^3$ thuộc lớp $C^1$ với $\lVert \mathbf{f} - \mathbf{f}_0 \rVert < \varepsilon$ tại mỗi điểm.
:::

Nash chứng minh điều này vào năm 1954 với hai chiều không gian nhiều hơn [@nash1954], và Kuiper hạ nó xuống $\mathbb{R}^3$ vào năm 1955 [@kuiper1955]. Mỗi mặt có thể được làm co ngắn bằng một phép vị tự với một hệ số nhỏ. Vậy mặt cầu đơn vị có các phép nhúng đẳng cự $C^1$ vào một quả cầu bán kính $0.01$, và mặt xuyến dẹt, hình vuông $[0, 1]^2$ với các cạnh đối được dán lại và $E = G = 1$, $F = 0$, có một phép nhúng đẳng cự $C^1$ vào không gian. Nó không có phép nhúng đẳng cự $C^2$ nào, vì theo @thm:gcv-compact-elliptic mỗi mặt compact thuộc lớp $C^2$ trong không gian có một điểm với $K > 0$. Cùng phương pháp đó cho các ánh xạ $C^1$ từ mặt phẳng hyperbolic vào không gian bảo toàn dạng cơ bản thứ nhất của nó.

Phương pháp thêm độ dài bằng các sóng nhỏ, gọi là các nếp gợn. Trong một chiều nó hoạt động như trong @fig:ccs-beyond. Một đường tròn bán kính $r < 1$ là co ngắn so với đường tròn có độ dài $2\pi$. Thêm $N$ sóng theo hướng pháp tuyến, với biên độ được chọn sao cho độ dài trở thành $2\pi$. Khi $N$ tăng các sóng nhỏ dần, các đường cong hội tụ đều về đường tròn bán kính $r$, và độ dài của chúng vẫn bằng $2\pi$. Trên một mặt, một sóng chỉ thêm độ dài theo một hướng. Nash và Kuiper lần lượt thêm sóng theo ba hướng, với tần số tăng dần từ bước này sang bước khác, và họ chứng tỏ rằng giới hạn có mặt phẳng tiếp xúc liên tục nhưng không có độ cong.

::: figure fig:ccs-beyond {fig=g3-ccs-beyond width=0.9}
Đường tròn bán kính $r = 0.7$ (nét đứt), và hai đường cong gợn sóng có độ dài $2\pi$ gần nó, với $N = 12$ và $N = 40$ sóng. Đường thứ hai gần đường tròn hơn và có cùng độ dài.
:::

Năm 2012 Borrelli, Jabrane, Lazarus và Thibert tính một phép nhúng như vậy của mặt xuyến dẹt và vẽ nó [@borrelli2012]. Mặt của họ có các nếp gợn ở nhiều thang bậc, mỗi thang mịn hơn nhiều so với thang trước, và pháp tuyến của nó quay theo một mẫu lặp lại từ thang này sang thang khác, gần với một fractal. Các hình vẽ cho thấy một mặt xuyến phủ đầy sóng bên trong sóng.

## Cặp Bonnet

Định lý Bonnet (@thm:egr-bonnet) nói rằng sáu hàm $E$, $F$, $G$, $e$, $f$, $g$ xác định một mặt sai khác một phép dời hình. Nói chung ít dữ liệu hơn là không đủ. Một [cặp Bonnet]{.idx} là một cặp mặt đẳng cự với nhau, có cùng độ cong trung bình tại các điểm tương ứng, và không bằng nhau. Bonnet tìm ra các ví dụ địa phương vào năm 1867. Trong một thời gian dài không ai biết liệu có tồn tại một cặp Bonnet compact hay không. Năm 2025 Bobenko, Hoffmann và Sageman-Furnas dựng hai mặt xuyến trong không gian tạo thành một cặp như vậy [@bobenko2025]. Các mặt xuyến của họ tự cắt, và câu hỏi cho các mặt compact nhúng vẫn còn mở.

## Mặt phẳng hyperbolic sống ở đâu

Vì không có mặt đầy đủ nào có $K = -1$ nằm trong không gian, mặt phẳng hyperbolic được nghiên cứu như một mặt trừu tượng. Với @thm:ccs-minding, @thm:ccs-hopf-rinow và @thm:ccs-hadamard người ta có thể chứng minh rằng mỗi mặt đầy đủ, đơn liên có $K = -1$ đẳng cự với $\mathbb{H}$. Cùng với mặt cầu và mặt phẳng, nó là một trong ba mô hình có độ cong hằng. Có những hình ảnh khác của nó, chẳng hạn như đĩa Poincaré, là ảnh của $\mathbb{H}$ qua một ánh xạ bảo giác từ nửa mặt phẳng lên đĩa đơn vị.

::: check chk:ccs-beyond
1. Mặt đinh ốc có $K = -1/(1 + v^2)^2$ trong bản đồ $(v\cos u, \ v\sin u, \ u)$. Vì sao định lý Efimov không áp dụng cho nó?
2. Vì sao mặt xuyến dẹt không có phép nhúng đẳng cự nào thuộc lớp $C^2$ vào không gian?
3. Các đường cong gợn sóng của @fig:ccs-beyond hội tụ đều về đường tròn bán kính $r$. Độ dài của chúng có hội tụ về độ dài của đường tròn không?
:::
