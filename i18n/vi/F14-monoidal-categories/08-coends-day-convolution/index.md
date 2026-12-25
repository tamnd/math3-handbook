---
title: Mút, đối mút, profunctor và tích chập Day
source: content/F14-monoidal-categories/08-coends-day-convolution/index.md
source_hash: "7fe47e03"
translator: agent
reviewed_by: ""
---

Một hoán vị của bốn điểm gồm một cách chọn các điểm bất động của nó và một hoán vị của các điểm còn lại không giữ yên điểm nào. Đếm theo cả hai cách, ta được $24 = 1 \cdot 9 + 4 \cdot 2 + 6 \cdot 1 + 4 \cdot 0 + 1 \cdot 1$, và @fig:cody-species cho thấy 24 trường hợp. Điều này trông giống quy tắc nhân hai chuỗi lũy thừa. Phải chăng đằng sau nó có một tích của các hàm tử?

::: figure fig:cody-species {fig=f14-cody-species width=0.95}
24 hoán vị của bốn điểm, được xếp theo tập các điểm bất động của chúng. Mỗi hàng chứa các hoán vị có $k$ điểm bất động, là các chấm được tô đặc. Tích ở bên trái là số tập gồm $k$ điểm nhân với số cách di chuyển tất cả các điểm còn lại.
:::

Có một tích như thế: chia tập hợp thành hai phần và đặt một cấu trúc lên mỗi phần. Một tích monoidal như vậy tồn tại cho các hàm tử trên mỗi phạm trù monoidal nhỏ. Nó được gọi là tích chập Day. Công thức của nó là một đối mút, một phép dựng của F6 để dán các tập hợp dọc theo một tác động. Vì vậy trước hết ta học cách tính với các mút và đối mút. Hai mục cuối dựng tích chập Day và chứng minh tính chất phổ dụng của nó.

## Mục tiêu

Sau chương này bạn có thể:

- tính một đối mút của các tập hữu hạn bằng cách dán, và tính một mút dưới dạng một tập gồm các họ;
- chứng minh các đẳng cấu bằng định lý Fubini và bổ đề đối Yoneda;
- hợp thành các profunctor, và tìm cặp profunctor liên hợp của một hàm tử;
- chẻ ra các lũy đẳng của một phạm trù trong bao Karoubi của nó;
- tính một tích chập Day, và nhận ra các hàm tử monoidal lỏng là các vị nhóm đối với nó;
- mở rộng một hàm tử monoidal lên các tiền bó.

## Kiến thức cần có

Từ F6 bạn cần [[yoneda-lemma|bổ đề Yoneda]] (@thm:yon-lemma), các [[coend|đối mút]] và mút (@def:kan-coend), các [[left-kan-extension|mở rộng Kan trái]] và các [[adjunction|phép liên hợp]]. Từ Chương 1 bạn cần các hàm tử monoidal lỏng và mạnh với các đẳng thức @eq:mnct-lax-assoc và @eq:mnct-lax-unit, và các phép biến đổi monoidal (@def:mnct-monoidal-transformation). Các chứng minh không dùng định lý nhất quán. Một ví dụ trong @sec:cody-universal có dùng nó (@cor:mlch-diagrams). Các môđun là các môđun của A6.
