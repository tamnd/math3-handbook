---
title: "Ánh xạ Gauss và dạng cơ bản thứ hai"
source: content/G3-curves-and-surfaces/05-gauss-map/index.md
source_hash: "b46c82a1"
translator: agent
reviewed_by: ""
---

Dạng cơ bản thứ nhất cho một con kiến trên một mặt biết cách đo, nhưng không cho biết mặt nằm trong không gian như thế nào. Mặt phẳng và mặt trụ có cùng dạng thứ nhất, vậy mà một mặt thì phẳng còn mặt kia thì cong. Sự khác biệt thể hiện ở các pháp tuyến. Trên mặt phẳng, chúng đều song song, còn trên mặt trụ chúng quay khi ta đi vòng quanh nó. @fig:gmap-opening dời các pháp tuyến của một quả đồi về gốc tọa độ, nơi các mũi của chúng vạch ra một miền trên mặt cầu đơn vị.

::: figure fig:gmap-opening {fig=g3-gmap-opening width=1.0}
Bên trái: một quả đồi tròn với các pháp tuyến đơn vị tại các điểm trên hai đường tròn, và đường tròn có độ dốc lớn nhất (nét đứt). Bên phải: ánh xạ Gauss gửi mỗi điểm tới mũi của pháp tuyến của nó trên mặt cầu đơn vị. Ảnh là một chỏm cầu, và đường tròn có độ dốc lớn nhất được ánh xạ tới mép của chỏm, nơi ánh xạ gập ngược lại.
:::

Ánh xạ từ mặt lên mặt cầu này là ánh xạ Gauss. Vi phân của nó tại một điểm, kèm theo một dấu, là toán tử hình dạng, một ánh xạ tuyến tính tự liên hợp của mặt phẳng tiếp xúc, và dạng toàn phương của nó là dạng cơ bản thứ hai. Dạng thứ hai cho độ cong pháp tuyến của mọi đường cong trên mặt chỉ từ tiếp tuyến của nó, đó là định lý Meusnier. Định lý phổ của đại số tuyến tính khi đó cho hai độ cong chính theo hai phương trực giao, và công thức Euler cho mọi độ cong pháp tuyến khác từ hai độ cong này. Từ các thành phần đó ta có các đường cong chính và các đường tiệm cận, các điểm rốn, bốn loại điểm và chỉ đồ Dupin. Mục cuối tính tất cả những điều này trong một bản đồ và bằng máy tính.

## Mục tiêu

Sau chương này bạn có thể:

- tính ánh xạ Gauss của một mặt và mô tả ảnh của nó, và chứng minh rằng vi phân của nó ánh xạ mỗi mặt phẳng tiếp xúc vào chính nó;
- chứng minh rằng toán tử hình dạng là tự liên hợp, và tính các hệ số $e$, $f$, $g$ của dạng cơ bản thứ hai trong một bản đồ;
- tìm độ cong pháp tuyến của một đường cong trên một mặt, và chứng minh và sử dụng định lý Meusnier;
- tìm các độ cong chính và các phương chính tại một điểm, chứng minh công thức Euler, và nhận ra các điểm rốn;
- quyết định một đường cong có phải là đường cong chính hay đường tiệm cận không, phân loại các điểm thành eliptic, hyperbolic, parabolic hay dẹt, và vẽ chỉ đồ Dupin;
- dẫn ra các phương trình Weingarten, tính các độ cong chính của mặt tròn xoay và của mặt xuyến, và tính chúng bằng máy tính cho mọi bản đồ.

## Kiến thức cần có

Bạn cần các mặt chính quy của Chương 3, với mặt phẳng tiếp xúc (@def:rsf-tangent-plane), vi phân của một ánh xạ (@def:rsf-differential), các trường pháp tuyến đơn vị và định hướng (@def:rsf-orientable). Bạn cũng cần dạng cơ bản thứ nhất của Chương 4 với ma trận $M$ của nó (@eq:ffm-matrix). Từ cuốn N2 bạn cần [[curvature|độ cong]] và [[osculating-circle|đường tròn mật tiếp]] của một đường cong, [[hessian-matrix|ma trận Hesse]] với công thức Taylor cấp hai (@thm:taylor-second-order-rn), và [[frenet-frame|hệ khung Frenet]] như trong Chương 1. Từ cuốn A1 bạn cần [[quadratic-form|các dạng toàn phương]], [[spectral-decomposition|định lý phổ]] cho [[symmetric-matrix|các ma trận đối xứng]] (@thm:spectral-real) và [[rayleigh-quotient|thương Rayleigh]] (@thm:rayleigh). Từ cuốn A2 bạn cần [[self-adjoint-operator|các toán tử tự liên hợp]] (@def:cip-self-adjoint).
