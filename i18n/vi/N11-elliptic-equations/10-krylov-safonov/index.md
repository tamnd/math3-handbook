---
title: "Phương trình dạng không divergence và định lý Krylov-Safonov"
source: content/N11-elliptic-equations/10-krylov-safonov/index.md
source_hash: "64a4ac06"
translator: agent
reviewed_by: ""
---

Một người chơi và một nhà cái cùng chơi một trò. Mỗi giây, người chơi dời một điểm trong mặt phẳng đi một bước ngẫu nhiên, còn nhà cái chọn độ rộng của bước đó theo mỗi hướng. Nhà cái có thể chọn lại tại mỗi vị trí, theo quy tắc bất kỳ, miễn là không hướng nào có phương sai nhỏ hơn một đơn vị và không hướng nào có phương sai lớn hơn năm đơn vị. Điểm xuất phát từ giữa một căn phòng. Xác suất để nó ra khỏi phòng qua cửa phía đông là bao nhiêu?

Xác suất $u(x)$ này, xem như hàm của điểm xuất phát $x$, là nghiệm của $\sum_{i,j} a_{ij} \, \partial_{ij} u = 0$. Ma trận $A(x)$ là lựa chọn của nhà cái. Không có gì bảo đảm rằng nó liên tục. Thế nhưng hai điểm xuất phát gần nhau có xác suất gần như bằng nhau, và cận cho hiệu của chúng không phụ thuộc vào nhà cái. Đó là định lý Krylov và Safonov, và nó là mục tiêu của chương này.

::: figure fig:eks-opening {fig=n11-eks-opening width=0.95}
Một ma trận có bước nhảy tại một điểm, trong không gian $3$ chiều. (a) Hai nghiệm của $A : D^2 u = 0$ trong hình cầu đơn vị với giá trị $0$ trên biên, vẽ dọc theo một đường kính: $u = 0$ và $u = |x|^{0.6} - 1$. (b) Ma trận $A = I + 4 \, \frac{x \otimes x}{|x|^2}$ trong một mặt phẳng qua $0$. Các trục của mỗi elip tỉ lệ với căn bậc hai của các giá trị riêng, $\sqrt5$ dọc theo tia và $1$ theo hướng vuông góc với tia.
:::

Các phương trình của Chương 3, 4 và 9 có dạng divergence. Ở đó ta nhân với một hàm thử rồi tích phân từng phần. Ở đây không làm được như thế, và ta cần một cách khác để đo một nghiệm. Cách này mang tính hình học. Đặt các mặt phẳng lên đồ thị của $u$ từ phía trên và xem chúng chạm vào đồ thị ở đâu. Các độ dốc của những mặt phẳng này lấp đầy một hình cầu, và nhờ phương trình, thể tích của hình cầu này chặn $u$.

Từ một ý tưởng này, do Alexandrov tìm ra, ta được một nguyên lý cực đại cho các hàm trong $W^{2,n}$, rồi nghiệm của bài toán Dirichlet, và sau đó, cùng với các hình lập phương của Chương 7, bất đẳng thức Harnack. Ở phần cuối, ta thấy vì sao điều này quan trọng với các phương trình như $F(D^2 u) = 0$, và ta xây dựng một lược đồ cho máy tính giữ được nguyên lý cực đại.

## Mục tiêu

Sau chương này bạn có thể:

- nói được nghiệm của một phương trình dạng không divergence là duy nhất trong không gian nào, và cho một ví dụ trong đó nó không duy nhất;
- chặn một hàm bằng chuẩn $L^n$ của $Lu$, nhờ tập tiếp xúc và các độ dốc của nó;
- giải $Lu = f$ trong $W^{2,p}$ với $a_{ij}$ liên tục và $p \ge n$;
- chuyển từ một ước lượng trên một hình lập phương sang mọi tỉ lệ nhờ một bổ đề phủ;
- chứng minh bất đẳng thức Harnack và tính liên tục Hölder với các hằng số chỉ phụ thuộc vào $n$, $a_0$ và $a_1$;
- quyết định xem một khuôn chín điểm dùng được cho những ma trận nào.

## Kiến thức cần có

Từ các Chương 1 và 2: phép làm trơn (@prop:esb-local-approximation), các lũy thừa của $|x|$ (@prop:esb-powers) và định lý nhúng (@thm:esm-embedding). Từ Chương 5: nguyên lý so sánh @cor:emx-comparison và dạng rời rạc của nó @prop:emx-discrete. Từ Chương 6: phương pháp liên tục (@thm:esc-continuity) và @lem:esc-absorb. Từ Chương 7: nghiệm mạnh, các hình lập phương dừng (@lem:ecz-stopping-cubes) và các ước lượng @thm:ecz-global và @thm:ecz-solvability. Từ N6: phép đổi biến (@thm:cvar-change-of-variables), định lý Sard (@thm:cvar-sard) và công thức bánh nhiều tầng (@prop:fub-layer-cake).

Ta viết $A : D^2 u = \sum_{i,j} a_{ij} \, \partial_{ij} u$. Vì $D^2 u$ đối xứng, chỉ phần đối xứng của $A$ có vai trò, và trong chương này $A$ luôn đối xứng. Các cận $a_0$ và $a_1$ là các cận trong @eq:ewk-elliptic: mọi giá trị riêng của $A(x)$ nằm giữa $a_0 > 0$ và $a_1$. Ký hiệu $|E|$ là độ đo của $E$, và $\omega_n = |B_1|$. Ta viết $V \Subset U$ nếu $V$ mở và $\bar V$ là một tập con compact của $U$, và viết $W^{2,p}_{\mathrm{loc}}(U)$ cho tập các hàm thuộc $W^{2,p}(V)$ với mọi $V \Subset U$.
