---
title: "Đa tạp symplectic, định lý Darboux và phương pháp Moser"
source: content/G16-symplectic-geometry/02-darboux-moser/index.md
source_hash: "7f313725"
translator: agent
reviewed_by: ""
---

Đẩy mỗi điểm của mặt cầu đơn vị ra xa trục, ở đúng độ cao của nó, tới hình trụ tiếp xúc với mặt cầu dọc theo xích đạo. Cắt hình trụ và trải phẳng nó ra. Kết quả là một bản đồ trái đất rất sai ở gần các cực, vậy mà không nước nào có diện tích sai. @fig:darb-cylinder cho thấy hai miền của mặt cầu và ảnh của chúng. Một bản đồ phẳng có thể giữ nguyên mọi diện tích, và không bản đồ phẳng nào có thể giữ nguyên mọi khoảng cách. Vậy một dạng diện tích không có hình dạng địa phương, còn một mêtric thì có. Một dạng symplectic trong số chiều $4$, một đối tượng tinh tế hơn thể tích, có hình dạng địa phương hay không?

::: figure fig:darb-cylinder {fig=g16-darb-cylinder width=0.95}
Phép chiếu mặt cầu đơn vị lên hình trụ, đã trải phẳng. Một điểm có kinh độ $\theta$ và độ cao $h$ đi tới điểm $(\theta, h)$. Hai miền tô nền của mặt cầu có cùng diện tích $\frac{\pi}{6}$, và ảnh của chúng cũng vậy.
:::

Câu trả lời là không, và một phương pháp duy nhất chứng minh điều đó. @sec:darb-opening làm cho câu hỏi trở nên chính xác. @sec:darb-examples tập hợp các ví dụ, trong đó các không gian xạ ảnh là ví dụ chính. @sec:darb-topology chỉ ra rằng dạng của một đa tạp đóng để lại một dấu vết trong đối đồng điều. @sec:darb-moser biến một đường các dạng thành một dòng. Đó là phương pháp Moser. @sec:darb-darboux dùng nó tại một điểm, và @sec:darb-volume dùng nó cho các dạng thể tích trên cả một đa tạp. @sec:darb-tubular dùng nó dọc theo một đa tạp con, kể cả khi có một nhóm compact tác động. @sec:darb-transitive dời một điểm bất kỳ tới một điểm bất kỳ khác.

## Mục tiêu

Sau chương này bạn có thể:

- nêu các ví dụ về đa tạp symplectic, và tính với dạng $\omega_{\mathrm{FS}}$ của không gian xạ ảnh;
- chứng tỏ rằng một đa tạp đóng không có dạng symplectic nào, khi đối đồng điều của nó cho biết điều đó;
- kiểm tra đa tạp Kodaira-Thurston: dạng của nó, nhóm của nó và số Betti thứ nhất của nó;
- viết ra phương trình Moser, giải nó, và nói tính compact được dùng ở đâu;
- chứng minh định lý Darboux, và tìm các tọa độ Darboux bằng tay trong mặt phẳng;
- quyết định khi nào hai dạng thể tích liên hệ với nhau bởi một vi phôi;
- mô tả một dạng symplectic ở gần một đa tạp con compact, cùng với một nhóm đối xứng nếu có;
- dời hữu hạn điểm tới hữu hạn điểm khác bằng các dòng Hamilton.

## Kiến thức cần có

Từ G4 ta dùng các đa tạp trơn và bổ đề bản đồ (@thm:smf-chart-lemma), và các dòng (@thm:vff-fundamental-flows). Ta cũng dùng công thức Cartan (@thm:dfm-cartan) và định lý Stokes (@thm:stk-stokes). Đối đồng điều của các dạng cũng đến từ cuốn sách đó, cùng với công thức đồng luân (@lem:drc-homotopy-formula) và bậc cao nhất (@thm:drc-top-cohomology). Một [[symplectic-form|dạng symplectic]] là một $2$-dạng đóng không suy biến tại mỗi điểm (@def:dfm-symplectic-form). Từ C8 ta dùng các tọa độ chính tắc (@def:cano-canonical-coordinates) và các phép biến đổi chính tắc (@def:cano-canonical-transformation). Từ @sec:slin-subspaces ta dùng phần bù symplectic của một không gian con.

Các dấu là các dấu của G4 và C8. Trên $\mathbb{R}^{2n}$ ta có $\omega_0 = \sum_i dq_i \wedge dp_i$, và trường của một hàm $H$ được cho bởi $\omega(X_H, \cdot) = dH$. Ta viết $z = q + ip$, và $J_0$ là phép nhân với $i$, nên $\omega_0(v, w) = \langle J_0v, w \rangle$. Một đa tạp không có biên, trừ khi bài viết nói khác. Một đa tạp đóng là compact, không có biên và khác rỗng. Một đa tạp symplectic $(M, \omega)$ có số chiều $2n$ mang định hướng mà trong đó $\omega^n$ dương. Một phép đẳng luân của $M$ là một ánh xạ trơn $\psi \colon [0, 1] \times M \to M$, $(t, x) \mapsto \psi_t(x)$, sao cho mỗi $\psi_t$ là một vi phôi và $\psi_0$ là ánh xạ đồng nhất.
