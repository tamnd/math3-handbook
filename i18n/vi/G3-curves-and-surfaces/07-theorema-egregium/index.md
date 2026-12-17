---
title: "Theorema Egregium"
source: content/G3-curves-and-surfaces/07-theorema-egregium/index.md
source_hash: "ed1fd591"
translator: agent
reviewed_by: ""
---

Một tờ giấy có thể cuộn thành một hình trụ hay một hình nón mà không bị kéo giãn hay rách, nhưng không thể bọc quanh một quả bóng. Các độ cong chính thay đổi khi tờ giấy bị uốn: tờ giấy phẳng có $k_1 = k_2 = 0$, còn mặt trụ bán kính $r$ có $k_1 = 0$ và $k_2 = -1/r$. Tích của chúng không thay đổi. Năm 1827 Gauss chứng minh rằng đây là một quy luật chung. Độ cong Gauss chỉ phụ thuộc vào dạng cơ bản thứ nhất, nên một phép uốn giữ nguyên mọi độ dài thì giữ nguyên $K$. Ông gọi kết quả này là một định lý tuyệt vời nhất, Theorema Egregium. @fig:egr-opening cho thấy tờ giấy ở ba hình dạng với $K = 0$.

::: figure fig:egr-opening {fig=g3-egr-opening width=1.0}
Một hình chữ nhật bằng giấy (trái) được cuộn thành một mảnh mặt trụ (giữa) và một mảnh mặt nón (phải) mà không bị kéo giãn. Cùng các đường lưới được vẽ trên cả ba. Các độ cong chính thay đổi, nhưng $K = 0$ tại mọi điểm của cả ba.
:::

Chứng minh xét các đạo hàm của hệ khung $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$ của một bản đồ. Các phần tiếp xúc của chúng được cho bởi các ký hiệu Christoffel, vốn chỉ phụ thuộc vào $E$, $F$, $G$. Các đạo hàm cấp ba hỗn hợp của $\mathbf{x}$ phải bằng nhau, và điều này cho ba phương trình giữa hai dạng cơ bản: phương trình Gauss và hai phương trình Codazzi-Mainardi. Phương trình Gauss biểu diễn $K$ qua các ký hiệu Christoffel. Sau đó chương chứng minh công thức Brioschi, công thức viết $K$ chỉ bằng $E$, $F$, $G$ và các đạo hàm của chúng. Các phương trình Gauss và Codazzi-Mainardi cũng là những điều kiện duy nhất: theo định lý Bonnet, sáu hàm thỏa mãn chúng là hai dạng cơ bản của một mặt, duy nhất sai khác một phép dời hình. Đây là sự tương tự cho mặt của định lý cơ bản của đường cong ở Chương 1.

## Mục tiêu

Sau chương này bạn có thể:

- viết các đạo hàm của $\mathbf{x}_u$, $\mathbf{x}_v$ và $\mathbf{N}$ trong hệ khung của một bản đồ, và tính các ký hiệu Christoffel từ $E$, $F$, $G$;
- suy ra phương trình Gauss và các phương trình Codazzi-Mainardi từ sự bằng nhau của các đạo hàm hỗn hợp;
- chứng minh Theorema Egregium, và tính $K$ từ $E$, $F$, $G$ bằng công thức Brioschi và bằng các dạng của nó cho tọa độ trực giao và cho tọa độ đẳng nhiệt;
- chứng minh rằng không có ánh xạ nào từ một mảnh mặt cầu lên mặt phẳng giữ nguyên độ dài, và đưa ra hai mặt có cùng $K$ tại các điểm tương ứng nhưng không đẳng cự;
- phát biểu định lý Bonnet và chứng minh rằng hai dạng cơ bản xác định một mặt sai khác một phép dời hình;
- xếp các đại lượng của Chương 3 đến Chương 6 thành các đại lượng nội tại và ngoại tại, và làm việc với một mặt chỉ được cho bởi $E$, $F$, $G$.

## Kiến thức cần có

Bạn cần dạng cơ bản thứ nhất và các phép đẳng cự địa phương (@def:ffm-first-fundamental-form, @thm:ffm-isometry-criterion) cùng tọa độ đẳng nhiệt (@def:ffm-isothermal) từ Chương 4. Bạn cần các phương trình Weingarten (@thm:gmap-weingarten) từ Chương 5, và độ cong Gauss với công thức của nó trong một bản đồ (@def:gcv-gauss-curvature, @thm:gcv-formulas) từ Chương 6. Chứng minh tính duy nhất đi theo chứng minh của @thm:scv-fundamental và dùng @thm:scv-linear-ode. Từ N2 bạn cần [[mixed-partial-derivative|đạo hàm riêng hỗn hợp]] và định lý Schwarz (@thm:schwarz), [[laplacian|toán tử Laplace]] và các tập [[path-connected|liên thông đường]]. Từ A1 bạn cần [[determinant|định thức]] của một ma trận $3 \times 3$ và các [[orthogonal-matrix|ma trận trực giao]].
