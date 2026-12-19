---
title: Hệ Hamilton và ánh xạ bảo toàn diện tích
source: content/N10-dynamical-systems/12-area-preserving/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một rôto quay không ma sát và nhận một cú đá tại mỗi thời điểm nguyên là hệ cơ học đơn giản nhất có chuyển động không đều đặn. Nếu $\theta$ là góc của nó và $r$ là tốc độ của nó sau một cú đá, thì một chu kỳ đưa $(\theta, r)$ tới $(\theta + r + K \sin\theta, \ r + K \sin\theta)$, trong đó $K$ đo độ mạnh của các cú đá. @fig:apm-opening cho thấy các quỹ đạo của ánh xạ này với $K = 0.97$.

::: figure fig:apm-opening {fig=n10-apm-opening panels=1 width=1.0}
Ánh xạ $(\theta, r) \mapsto (\theta + r + K\sin\theta, \ r + K\sin\theta)$ với $K = 0.97$ trên hình vuông $[0, 2\pi)^2$, với cả hai tọa độ lấy modulo $2\pi$. Trong $30$ quỹ đạo dài $800$ bước, xuất phát trên các đường $\theta = 0$ và $\theta = \pi$, $18$ quỹ đạo vẫn đều đặn được vẽ đậm. Chúng tạo thành các vòng kín quanh $(\pi, 0)$, các chuỗi đảo và vài đường cong chạy ngang hình vuông. Các ô nhạt là các ô mà một quỹ đạo dài $10^5$ bước từ $(0.001, 0.001)$ đi qua. Đường màu nhấn là một quỹ đạo tuần hoàn kiểu $377/610$ đi qua $\theta = \pi$, gần một đường cong mà trên đó ánh xạ quay các điểm đi $(\sqrt5 - 1)/2$ vòng.
:::

Hình có ba loại quỹ đạo. Một số lấp đầy các đường cong kín đi một vòng quanh hình vuông, và ánh xạ di chuyển các điểm dọc theo chúng như một phép quay của đường tròn. Một số lấp đầy các vòng nhỏ trong các chuỗi đảo. Phần còn lại lang thang trong một biển mà không đường cong nào giữ được chúng. Không có đĩa điểm xuất phát nào bị hút vào một điểm bất động, vì ánh xạ bảo toàn diện tích, như mọi ánh xạ đến từ một hệ cơ học không ma sát. Chương này giải thích vì sao các ánh xạ như vậy bảo toàn diện tích, điều đó cấm gì, và điều đó cho phép gì.

Sau các ma trận symplectic và sự hồi quy, chương bàn về các ánh xạ xoắn và các đường tròn bất biến của chúng, rồi đến bi-a, và cuối cùng trở lại biển hỗn loạn.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích vì sao các ánh xạ thời gian và các ánh xạ Poincaré của một hệ Hamilton bảo toàn diện tích, và chứng minh điều đó cho một lát cắt của một hệ có hai bậc tự do;
- kiểm tra điều kiện symplectic cho một ma trận, ghép cặp các trị riêng của nó, và phân loại một điểm bất động của một ánh xạ bảo toàn diện tích theo vết của nó;
- chứng minh định lý hồi quy Poincaré bằng thể tích Jordan, và suy ra rằng một ánh xạ bảo toàn diện tích không có điểm bất động hút;
- viết một ánh xạ xoắn bằng một hàm sinh, tìm các quỹ đạo tuần hoàn của nó như các điểm tới hạn của một tổng, và tính thặng dư Greene;
- phát biểu định lý Poincaré-Birkhoff và định lý của Kolmogorov, Arnold và Moser, cùng với điều kiện Diophantus;
- tính ánh xạ bi-a của một bàn lồi, chứng minh rằng nó bảo toàn diện tích, tìm các quỹ đạo chu kỳ $2$ của nó, và tìm các tụ quang của elip.

## Kiến thức cần có

N4, Chương 4 cho công thức Liouville và các dòng bảo toàn thể tích (@thm:dep-liouville, @prop:dep-volume), và N4, Chương 10 cho các hệ Hamilton (@def:lyap-hamiltonian). N2, Chương 10 và 11 cho thể tích Jordan và phép đổi biến (@def:jordan-measurable, @prop:volume-additive, @thm:change-of-variables). A2, Chương 10 cho các dạng thay phiên và các cơ sở symplectic (@thm:form-symplectic-basis). Từ cuốn sách này bạn cần các ánh xạ Poincaré (@thm:orb-poincare-map), các điểm bất động hyperbolic (@def:hgr-hyperbolic-fixed-point), các điểm đồng luân và định lý Melnikov (@def:stm-homoclinic-point, @thm:stm-melnikov), số quay (@def:rotn-rotation-number) và móng ngựa của Smale và Birkhoff (@thm:hors-smale-birkhoff).
