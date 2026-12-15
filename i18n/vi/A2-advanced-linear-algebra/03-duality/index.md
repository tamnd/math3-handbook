---
title: Đối ngẫu
source: content/A2-advanced-linear-algebra/03-duality/index.md
source_hash: "14cd03d4"
translator: agent
reviewed_by: ""
---

Một hàm tuyến tính $\varphi(x, y) = x + 2y$ trên mặt phẳng là một dụng cụ đo. Nó nhận một vectơ và trả về một số. @fig:dual-opening vẽ nó thành một chồng các đường thẳng song song, là các đường mà trên đó $\varphi$ nhận các giá trị $\dots, -1, 0, 1, 2, \dots$. Để đọc $\varphi(v)$, hãy đếm số đường mà mũi tên $v$ cắt qua. Các dụng cụ này có thể được cộng với nhau và nhân với vô hướng, nên chúng tạo thành một không gian vectơ của riêng chúng, không gian đối ngẫu $V^{*}$.

::: figure fig:dual-opening {fig=a2-dual-opening width=0.8}
Phiếm hàm $\varphi(x, y) = x + 2y$ được vẽ bằng các đường mức $\varphi = k$ của nó với các số nguyên $k$. Mũi tên $v = (1, 1)$ kết thúc trên đường 3, nên $\varphi(v) = 3$. Mũi tên $u = (2, -1)$ nằm trên đường 0, là hạt nhân của $\varphi$, nên $\varphi(u) = 0$.
:::

Đối ngẫu biến các câu hỏi về vectơ thành các câu hỏi về các hàm đo chúng. Một không gian con trở thành tập các phép đo bằng không trên nó. Một ánh xạ tuyến tính $T$ trở thành một ánh xạ $T'$ đi theo chiều ngược lại. Chuyển vị của một ma trận, thứ mà A1 dùng như một phép toán hình thức trên hàng và cột, có được một ý nghĩa: nó là ma trận của $T'$. Với cách nhìn này, đẳng thức giữa hạng hàng và hạng cột có một chứng minh ngắn.

Đối ngẫu cũng là một công cụ thực hành. Phép lấy giá trị tại một điểm, tích phân trên một khoảng và vết của một ma trận đều là các phiếm hàm. Mục cuối chứng minh rằng nội suy Lagrange là một cơ sở đối ngẫu, và một công thức cầu phương như công thức Simpson là một phiếm hàm được viết trong cơ sở đó.

## Mục tiêu

Học xong chương này, bạn có thể:

- cho các ví dụ về phiếm hàm tuyến tính và tính toán với chúng như các hàng;
- tìm cơ sở đối ngẫu của một cơ sở của $F^n$ từ một ma trận nghịch đảo;
- mô tả ánh xạ từ $V$ vào không gian song đối ngẫu của nó, và giải thích vì sao nó không cần cơ sở và vì sao nó không là toàn ánh trong trường hợp vô hạn chiều;
- tính các linh hóa tử và dùng công thức $\dim W + \dim W^0 = \dim V$;
- định nghĩa ánh xạ đối ngẫu, tìm ma trận của nó, và dùng nó để chứng minh hạng hàng bằng hạng cột;
- nhìn nội suy Lagrange và các công thức cầu phương như những mệnh đề về một cơ sở đối ngẫu.

## Kiến thức cần có

Từ A1 bạn cần [[linear-map|ánh xạ tuyến tính]] và [[matrix-of-map|ma trận]] của chúng (Chương 6), [[transpose|chuyển vị]] (Chương 3), [[row-space|không gian hàng]] và định lý hạng hàng bằng hạng cột (Chương 5), và [[trace|vết]] (Chương 8). Từ Chương 1 bạn cần [[hom-space|không gian các ánh xạ tuyến tính]], cơ sở của không gian vô hạn chiều và @thm:fld-free-on-basis. Từ Chương 2 bạn cần [[quotient-space|không gian thương]] và định lý đẳng cấu thứ nhất. Mục cuối dùng [[interpolating-polynomial>|đa thức nội suy]] và [[simpson-rule>|công thức Simpson]] từ các tập về hàm số và về giải tích.
