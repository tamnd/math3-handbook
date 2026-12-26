---
title: "Varifold và định lý chính quy Allard"
source: content/N20-geometric-measure-theory/10-varifolds-allard/index.md
source_hash: "f92280ca"
translator: agent
reviewed_by: ""
---

Hãy nhúng một khung dây vào nước xà phòng rồi nhấc nó ra. Màng căng trên khung thường gồm nhiều tấm trơn, và cứ ba tấm gặp nhau dọc theo một cạnh. Một màng như vậy kéo mạnh như nhau theo mọi hướng, nên nó ở trạng thái cân bằng. @fig:vrfd-opening cho thấy điều tương tự với số chiều ít hơn một. Chương này nghiên cứu các mặt ở trạng thái cân bằng, ở một dạng cho phép có cạnh, có số bội và có giới hạn.

::: figure fig:vrfd-opening {fig=n20-vrfd-opening width=0.95}
(a) Ba đoạn thẳng từ một điểm với các góc $120°$. (b) Hai đường chéo của hình vuông đơn vị, tức bốn đoạn thẳng gặp nhau theo góc vuông. Các vectơ đơn vị dọc theo các đoạn thẳng có tổng $0$ trong cả hai hình. (c) Một mạng ngắn hơn với cùng bốn đầu mút.
:::

Đối tượng là *varifold*: một độ đo ghi lại mặt nằm ở đâu, ở đó bao nhiêu lần, và các mặt phẳng tiếp xúc của nó chỉ theo những hướng nào. Phần đầu của chương tìm những gì suy ra từ sự cân bằng hoặc từ một cận cho độ cong. Phần thứ hai chứng minh định lý Allard. Nếu một mặt như vậy trông gần giống một mặt phẳng trong một hình cầu thì nó là một đồ thị lớp $C^{1,\alpha}$ trong một hình cầu nhỏ hơn.

## Mục tiêu

Sau chương này bạn có thể:

- tìm varifold của một mặt có số bội, và giới hạn của một dãy varifold;
- tính biến phân bậc nhất của các đoạn thẳng, mạng, mặt trơn và nón;
- quyết định xem một mạng hoặc một nón có dừng hay không;
- chứng minh công thức đơn điệu, và dùng nó để tìm mật độ và các cận dưới cho diện tích;
- trích ra một dãy varifold hội tụ, và nói giới hạn của nó còn giữ những gì;
- chặn độ nghiêng của các mặt phẳng tiếp xúc bằng độ cao của mặt;
- xấp xỉ một varifold gần phẳng bằng đồ thị của một hàm Lipschitz, rồi bằng một hàm điều hòa;
- chứng minh định lý chính quy Allard từ sự giảm của độ dôi;
- tìm các điểm chính quy và các điểm kỳ dị của các ví dụ;
- chạy một phương pháp giảm cho các mạng và các mặt được chia tam giác, và kiểm tra kết quả của nó.

## Kiến thức cần có

Từ N6: các định lý hội tụ (@thm:mct-fatou, @thm:mct-dominated) và bổ đề phủ Vitali (@thm:ldiff-vitali-lemma). Từ N11: định lý Rellich-Kondrachov (@thm:esm-rellich-kondrachov) và bất đẳng thức Poincaré (@cor:esm-sobolev-poincare). Từ N9: các hàm điều hòa, với giá trị trung bình của chúng (@thm:plp-mean-value), các cận cho đạo hàm của chúng (@prop:plp-gradient) và bổ đề Weyl (@thm:plp-weyl).

Từ Chương 1: các độ đo Radon, giới hạn yếu-sao và tính compact (@prop:hcov-weak-limits, @thm:hcov-weak-compactness), định lý biểu diễn Riesz cho các độ đo vectơ (@thm:hcov-vector-riesz), các điểm Lebesgue (@cor:hcov-lebesgue-points), và mật độ (@def:hcov-density, @thm:hcov-density-comparison). Từ Chương 2: mở rộng các ánh xạ Lipschitz (@thm:lipf-kirszbraun) và đạo hàm của chúng (@thm:lipf-rademacher). Từ Chương 3: công thức diện tích (@thm:arco-area) và diện tích của một đồ thị (@prop:arco-surfaces). Từ Chương 4: các tập khả trường (@def:rcfb-rectifiable), các mặt phẳng tiếp xúc của chúng (@thm:rcfb-tangent, @cor:rcfb-locality) và công thức diện tích trên chúng (@thm:rcfb-area).

Bài viết so sánh varifold với các tập có chu vi hữu hạn (Chương 6) và với các dòng (Chương 8), nhưng không chứng minh nào dùng các chương này.

“Mục 10.3” và các cách viết tương tự chỉ các mục của chương này. Chữ $U$ luôn là một tập con mở của $\mathbb{R}^n$, và $m$ là một số nguyên với $1 \le m \le n$. Trong các Mục 10.6 đến 10.8, ta lấy $m < n$. Hình cầu $B(x, r)$ là mở, còn $\overline{B}(x, r)$ là đóng. Thể tích của hình cầu đơn vị của $\mathbb{R}^m$ là $\omega_m$, và $\mu \llcorner A$ là thu hẹp của một độ đo $\mu$ lên một tập $A$. Chữ $C$ chỉ một hằng số có thể thay đổi từ dòng này sang dòng khác; ta nói rõ nó phụ thuộc vào gì.
