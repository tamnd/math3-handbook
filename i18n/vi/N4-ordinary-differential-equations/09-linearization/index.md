---
title: "Điểm cân bằng và tuyến tính hóa"
source: content/N4-ordinary-differential-equations/09-linearization/index.md
source_hash: "7f5cced9"
translator: agent
reviewed_by: ""
---

Một con lắc có ma sát có hai loại điểm nghỉ: treo thẳng xuống, và cân bằng thẳng đứng hướng lên. Gần điểm thứ nhất, mọi chuyển động dao động với biên độ ngày càng nhỏ rồi dừng lại. Gần điểm thứ hai, hầu hết mọi chuyển động đều rơi ra xa, và chỉ một tập mỏng các chuyển động leo lên đúng tới đỉnh. @fig:lzn-opening cho thấy cả hai trong mặt phẳng pha, bên cạnh các hệ tuyến tính của Chương 2 mà đạo hàm của trường cho tại mỗi điểm nghỉ. Gần mỗi điểm nghỉ, hai bức tranh khớp nhau. Chương này làm cho sự khớp nhau đó trở nên chính xác và tìm ra nơi nó không còn đúng.

::: figure fig:lzn-opening {fig=n4-lzn-opening width=1.0}
Con lắc tắt dần $x_1' = x_2$, $x_2' = -\sin x_1 - x_2/2$. Trái: các quỹ đạo trong cửa sổ $|x_1| \le 4.4$, $|x_2| \le 2.6$. Các điểm cân bằng $(0, 0)$ và $(\pm 2\pi, 0)$ hút các quỹ đạo gần chúng. Qua các điểm yên ngựa $(\pm\pi, 0)$ (vòng tròn rỗng) có các đường cong gồm các điểm dần tới điểm yên ngựa (màu nhấn) và các điểm đi ra từ nó (nét đứt màu nhấn). Giữa: hệ tuyến tính tại $(0, 0)$, một điểm tiêu ổn định. Phải: hệ tuyến tính tại $(\pi, 0)$, một điểm yên ngựa với hai đường thẳng vectơ riêng của nó.
:::

Các hệ tuyến tính của Chương 2 được giải bằng hàm mũ $e^{tA}$, và các chân dung pha của chúng chỉ có vài loại. Một hệ phi tuyến $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ hiếm khi giải được, nhưng tại một điểm cân bằng $\mathbf{p}$, ma trận Jacobi $A = D\mathbf{f}(\mathbf{p})$ cho một hệ tuyến tính, gọi là tuyến tính hóa. Đạo hàm của dòng tại $\mathbf{p}$ là $e^{tA}$. Nếu mọi trị riêng của $A$ có phần thực âm, thì $\mathbf{p}$ hút mọi nghiệm ở gần với tốc độ mũ. Ta chứng minh điều này bằng một chuẩn thích nghi với $A$. Nếu không có trị riêng nào nằm trên trục ảo, điểm cân bằng là hyperbolic. Khi đó định lý Hartman-Grobman nói rằng gần $\mathbf{p}$, dòng chính là dòng tuyến tính được nhìn qua một phép đổi tọa độ liên tục. Định lý đa tạp ổn định nói rằng các điểm dần tới một điểm yên ngựa tạo thành một đường cong hoặc một mặt trơn, tiếp xúc với các vectơ riêng ổn định. Ta chứng minh định lý này cho một điểm yên ngựa phẳng bằng một ánh xạ co, và một chương trình tính nó. Khi một trị riêng nằm trên trục ảo, tuyến tính hóa không quyết định được: một tâm tuyến tính có thể trở thành một đường xoắn ốc theo chiều nào cũng được. Tại nơi một điểm cân bằng mất tính hyperbolic khi một tham số thay đổi, chân dung pha có thể thay đổi. Hai thay đổi như vậy là rẽ nhánh yên-nút và rẽ nhánh Hopf, tại đó một quỹ đạo tuần hoàn ra đời.

## Mục tiêu

Sau chương này bạn có thể:

- tìm các điểm cân bằng của một hệ phẳng, tính ma trận Jacobi tại mỗi điểm, và phân loại tuyến tính hóa;
- chứng tỏ rằng đạo hàm của dòng tại một điểm cân bằng là $e^{tA}$;
- chứng minh rằng một điểm cân bằng có mọi trị riêng với phần thực âm hút các nghiệm ở gần với tốc độ mũ, bằng một tích trong thích nghi;
- phát biểu định lý Hartman-Grobman, chứng minh nó trong số chiều một, và nói một liên hợp tô pô giữ lại gì và làm mất gì;
- phát biểu định lý đa tạp ổn định, chứng minh nó cho một điểm yên ngựa phẳng bằng một ánh xạ co trên các hàm, và tính các đa tạp ổn định và không ổn định bằng số;
- đưa ra các ví dụ mà ở đó tuyến tính hóa không quyết định được dáng điệu;
- nhận ra một rẽ nhánh yên-nút và một rẽ nhánh Hopf trong một họ các hệ phẳng.

## Kiến thức cần có

Từ Chương 1, bạn cần các điểm cân bằng và tiêu chuẩn đạo hàm (@def:foe-equilibrium, @prop:foe-sign-test) và các rẽ nhánh (@def:foe-bifurcation, @prop:foe-saddle-node). Từ Chương 2, bạn cần nghiệm $e^{tA}$ của một hệ tuyến tính (@thm:lsys-exp-solution) và sự phân loại các hệ phẳng (@thm:lsys-classification). Từ Chương 3, bạn cần dòng (@def:exu-flow) và sự kiện một nghiệm nằm trong một tập compact thì tồn tại với mọi thời gian (@thm:exu-blowup). Từ Chương 4, bạn cần phương trình biến phân (@def:dep-variational) và đạo hàm của dòng (@thm:dep-differentiable). Từ N2, bạn cần ma trận Jacobi (@def:jacobian-matrix, @thm:jacobian-represents-derivative), và từ N3 định lý điểm bất động Banach (@thm:cmap-banach). Từ A2, bạn cần định lý Schur (@thm:spec-schur) và chuẩn gần bán kính phổ (@lem:man-norm-near-rho).
