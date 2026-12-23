---
title: "Tóm tắt"
source: content/N11-elliptic-equations/10-krylov-safonov/summary.md
source_hash: "5aa1b5b1"
translator: agent
reviewed_by: ""
---

- Một phương trình $-A : D^2 u = f$ với $A$ đo được không có dạng yếu. Với $A = I + b \, \frac{x \otimes x}{|x|^2}$, hàm $|x|^\gamma - 1$ là một nghiệm thứ hai của bài toán Dirichlet với $f = 0$. Hàm này thuộc $W^{2,p}(B_1)$ khi và chỉ khi $p < \frac{n}{2 - \gamma}$, và ngưỡng này nhỏ hơn $n$ (@prop:eks-nonuniqueness).
- Tại một điểm của tập tiếp xúc trên, một mặt phẳng chạm vào đồ thị từ phía trên (@def:eks-contact). Các độ dốc của những mặt phẳng này lấp đầy một hình cầu (@lem:eks-contact), và thể tích của hình cầu đó không vượt quá tích phân của $|\det D^2 u|$.
- Nguyên lý cực đại Alexandrov chặn $\max u$ bằng $C_n \, \frac{d}{a_0} \, \lVert f_+ \rVert_{L^n}$ với $u \in W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$ và $u \le 0$ trên biên, trong đó tích phân chỉ lấy trên tập mà $u$ lớn (@thm:eks-abp). Nguyên lý này cũng đúng khi có một số hạng trôi bị chặn (@prop:eks-abp-drift).
- Với $c \ge 0$, nghiệm mạnh trong $W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$ là duy nhất (@cor:eks-uniqueness). Trong một miền có thể tích nhỏ, $c$ có thể có dấu bất kỳ (@prop:eks-small-volume).
- Nếu $A$ liên tục trên $\bar U$ và $\partial U$ trơn, thì $Lu = f$ với $u = 0$ trên $\partial U$ có đúng một nghiệm trong $W^{2,p}(U)$ với mỗi $f \in L^p(U)$, $p \ge n$, $p > 1$ (@thm:eks-solvability).
- Một hàm chắn (@lem:eks-barrier) và nguyên lý cực đại cho thấy: một nghiệm trên $u \ge 0$ không vượt quá $1$ tại một điểm nào đó của $Q_3$ thì nhỏ hơn $M$ trên một tập có độ đo ít nhất là $\mu$ trong $Q_1$ (@lem:eks-measure).
- Một bổ đề phủ (@lem:eks-covering) chuyển điều này sang mọi tỉ lệ. Vì thế $|\{ u > t \} \cap Q_1|$ giảm như $t^{-\varepsilon}$ (@thm:eks-weak-harnack). Số mũ phải nhỏ nếu $\frac{a_1}{a_0}$ lớn (@ex:eks-decay).
- Các nghiệm thỏa mãn bất đẳng thức Harnack (@thm:eks-harnack) và liên tục Hölder (@thm:eks-holder), với các hằng số chỉ phụ thuộc vào $n$, $a_0$ và $a_1$.
- Hiệu của hai nghiệm của $F(D^2 u) = 0$ là nghiệm của một phương trình tuyến tính với các hệ số bị chặn. Vì thế các nghiệm thuộc lớp $C^2$ có một ước lượng trong $C^{1,\gamma}$ mà không cần $F$ lồi (@prop:eks-c1-estimate).
- Chín điểm của một lưới là đủ cho một lược đồ đơn điệu khi và chỉ khi $a_{11}, a_{22} \ge |a_{12}|$. Điều này đúng với mọi phép quay các trục khi và chỉ khi tỉ số của các giá trị riêng không vượt quá $3 + 2 \sqrt2$ (@prop:eks-nine-points). Với các nghiệm trơn, sai số có cấp $h^2$ (@prop:eks-convergence). Các trọng số cho các xác suất của một bước ngẫu nhiên (@eq:eks-walk).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A : D^2 u$ | tổng các tích của các hệ số a_ij và các đạo hàm cấp hai của u | @sec:eks-opening |
| $\Gamma^+$ | tập tiếp xúc trên của một hàm, gồm các điểm mà tại đó một mặt phẳng chạm vào đồ thị từ phía trên | @sec:eks-abp |
| $C_n$ | hằng số 1/(n omega_n^(1/n)) của nguyên lý cực đại Alexandrov, viết là C_n | @sec:eks-abp |
| $Q_l$ | hình lập phương đóng có tâm 0 và cạnh l, viết là Q_l | @sec:eks-measure |
| $Q_l(x_0)$ | hình lập phương đóng có tâm x_0 và cạnh l, viết là Q_l(x_0) | @sec:eks-measure |
| $\varphi$ | hàm chắn, một hàm ít nhất là 2 trên Q_3 và là nghiệm dưới bên ngoài Q_1 | @sec:eks-measure |
| $M$ | giá trị lớn nhất của hàm chắn, độ cao trong ước lượng độ đo | @sec:eks-measure |
| $\mu$ | độ đo nhỏ nhất của phần của Q_1 mà trên đó một nghiệm trên nhỏ hơn M | @sec:eks-measure |
| $\varepsilon$ | số mũ trong ước lượng về sự giảm của tập mà trên đó một nghiệm trên lớn | @sec:eks-covering |
| $\mathcal{S}$ | không gian các ma trận đối xứng n x n | @sec:eks-nonlinear |
| $F$ | một hàm của một ma trận đối xứng, vế trái của một phương trình phi tuyến hoàn toàn | @sec:eks-nonlinear |
| $F_{ij}$ | đạo hàm của F theo phần tử ij của ma trận, viết là F_{ij} | @sec:eks-nonlinear |
| $\delta_e^2 u$ | sai phân cấp hai của một hàm lưới theo hướng e | @sec:eks-computing |
| $w_e$ | trọng số của hướng e trong một lược đồ sai phân | @sec:eks-computing |
| $L_h$ | toán tử sai phân với bước h, viết là L_h | @sec:eks-computing |
