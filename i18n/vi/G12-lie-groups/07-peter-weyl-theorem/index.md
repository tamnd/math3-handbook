---
title: "Các nhóm compact và định lý Peter-Weyl"
source: content/G12-lie-groups/07-peter-weyl-theorem/index.md
source_hash: "f0f4e76c"
translator: agent
reviewed_by: ""
---

Xoay một quả bóng một góc $90^\circ$ quanh một trục mà bạn chọn ngẫu nhiên. Sau đó xoay nó lần nữa quanh một trục ngẫu nhiên mới, rồi lần nữa. Điểm được đánh dấu của quả bóng di chuyển trên mặt cầu, và sau vài lần xoay, mọi dấu vết của vị trí ban đầu của nó mất đi (@fig:pewe-opening). Cần bao nhiêu lần xoay?

::: figure fig:pewe-opening {fig=g12-pewe-opening width=1.0}
Một quả bóng sau 1, 2 và 4 lần xoay góc $90^\circ$ quanh các trục ngẫu nhiên. Các chấm là 400 vị trí có thể có của điểm lúc đầu nằm ở cực bắc. Sau một lần xoay, tất cả đều ở nửa trên. Sau bốn lần xoay, chúng trông như phân phối đều.
:::

Một bước ngẫu nhiên trên đường tròn dễ nghiên cứu bằng một chuỗi Fourier, vì các hàm $e^{imt}$ vừa là các đồng cấu vừa là một cơ sở trực chuẩn. Với một nhóm không giao hoán, các ma trận thay cho các số này. Chương này chứng minh rằng các phần tử của các biểu diễn ma trận unita của một nhóm compact đủ để dựng mọi hàm trong $L^2(G)$. Chứng minh tìm ra các biểu diễn dưới dạng các không gian riêng của các toán tử tích phân.

Mục 7.2 chứng minh rằng các phần tử này trực giao, và các Mục 7.3 và 7.4 chứa các toán tử và định lý. Mục 7.5 suy ra rằng mỗi nhóm Lie compact là một nhóm ma trận. Mục 7.6 có chuỗi Fourier, Mục 7.7 xét mọi biểu diễn unita, và Mục 7.8 xét các hàm trên các mặt cầu và các không gian xạ ảnh. Mục 7.9 trả lời câu hỏi về quả bóng.

## Mục tiêu

Sau chương này, bạn có thể:

- dùng tính trực giao của các hệ số ma trận và của các đặc trưng để tách một biểu diễn;
- giải thích vì sao một toán tử tích chập là compact, và các không gian riêng của nó chứng minh định lý Peter-Weyl như thế nào;
- chứng minh rằng một nhóm Lie compact đẳng cấu với một nhóm đóng gồm các ma trận unita;
- viết một hàm trên một nhóm compact thành một chuỗi Fourier, và tính chuẩn của nó từ các hệ số;
- tìm các phần bất khả quy của $L^2(G/H)$ bằng luật thuận nghịch Frobenius;
- chặn trên khoảng cách từ một bước ngẫu nhiên trên một nhóm compact đến độ đo Haar.

## Kiến thức cần có

Từ các Chương 2 và 3: các đồng cấu liên tục là trơn, và các nhóm con đóng là các nhóm Lie. Từ Chương 5: độ đo Haar và các tích vô hướng bất biến. Từ Chương 6: các biểu diễn bất khả quy của $SU(2)$ và $SO(3)$ và các đặc trưng của chúng. Từ N3: định lý Stone-Weierstrass. Từ N6: các không gian $L^p$ và định lý Fubini. Từ N7: các hệ trực chuẩn đầy đủ và định lý phổ cho các toán tử compact tự liên hợp.
