---
title: "Phép biến đổi chính tắc và móc Poisson"
source: content/C8-classical-mechanics/08-canonical-transformations/index.md
source_hash: "3dae1bb7"
translator: agent
reviewed_by: ""
---

Dao động tử $H = \frac12(q^2 + p^2)$ chạy trên các đường tròn. Theo góc $\varphi$ và biến $I = \frac12(q^2 + p^2)$ của @fig:cano-opening, các phương trình của nó là $\varphi' = 1$ và $I' = 0$. Không còn gì phải giải. Ta được phép đổi các biến $(q, p)$ như thế nào để các phương trình Hamilton giữ nguyên dạng với mọi $H$?

::: figure fig:cano-opening {fig=c8-cano-opening width=0.95}
Dao động tử trong hai hệ tọa độ chính tắc. (a) Mặt phẳng của $q$ và $p$ bỏ đi gốc tọa độ. (b) Mặt trụ của góc $\varphi$ và $I > 0$, được cắt ra tại $\varphi = \pm\pi$. Các đường tròn trở thành các đường thẳng $I = \frac12, 1, \dots, \frac52$. Các ô tô bóng có cùng diện tích $0.4$ trong cả hai hình, và các mũi tên cho thấy hướng của chuyển động.
:::

Câu trả lời là: đúng những phép đổi giữ nguyên dạng symplectic $\omega = dq \wedge dp$. Cũng dạng đó cho một phép nhân các hàm, là móc Poisson $\{f, g\}$. Nó cho biết $f$ thay đổi thế nào dọc theo dòng của $g$, và nó tìm ra các hằng số chuyển động mới từ các hằng số cũ. Ở cuối chương ta dựng những phương pháp tính mà mỗi bước của chúng cũng là một phép đổi loại này. Chúng theo dõi một hành tinh qua một nghìn vòng, và năng lượng không trôi đi xa.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định bằng một ma trận, bằng các móc hoặc bằng các dạng xem một ánh xạ có chính tắc hay không;
- tính các móc Poisson, và dùng đồng nhất thức Jacobi;
- tìm một tích phân đầu mới từ hai tích phân đầu đã biết, và nói khi nào nó không mới;
- tính các móc của mômen động lượng và của vectơ Runge-Lenz;
- nâng một ánh xạ của $Q$ lên $T^*Q$, và tìm hàm sinh ra một đối xứng được nâng;
- tìm tọa độ chính tắc cho một dạng diện tích trong mặt phẳng, và phát biểu định lý Darboux;
- tích phân một hệ tách được bằng phương pháp Euler symplectic và phương pháp Störmer-Verlet, và nói chúng giữ nguyên những gì và không giữ nguyên những gì.

## Kiến thức cần có

Từ Chương 7 bạn cần các phương trình Hamilton trên $T^*Q$ (@thm:hmec-hamilton-equations, @prop:hmec-coordinates). Chương này lấy các chứng minh của nó từ G4: dạng chính tắc $\omega$ (@thm:dfm-symplectic-canonical), [[hamiltonian-vector-field|các trường Hamilton]] và các dòng của chúng (@def:dfm-hamiltonian-field, @thm:dfm-hamiltonian-flow), kéo lùi (@def:dfm-pullback), công thức Cartan (@thm:dfm-cartan) và [[lie-bracket-vector-fields|móc]] của các trường (@def:vff-lie-bracket). Mục 8.4 dùng các tác động trơn của [[lie-group|các nhóm Lie]] (@def:lgp-smooth-action). Từ A2 bạn cần các cơ sở symplectic (@thm:form-symplectic-basis), và từ N4 [[first-integral|các tích phân đầu]] (@def:exu-first-integral). Từ Chương 1 của tập này bạn cần bài toán Kepler và vectơ Runge-Lenz (@def:nwtn-runge-lenz).
