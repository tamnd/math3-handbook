---
title: Môđun trên một vành
source: content/A6-modules/01-modules-over-rings/index.md
source_hash: "a542c2af"
translator: agent
reviewed_by: ""
---

Bốn môđun nằm cạnh nhau trong @fig:lmod-opening. Chiếc đồng hồ $\mathbb{Z}/12$ là một môđun trên $\mathbb{Z}$: một số nguyên $n$ dời một điểm đi $n$ bước. Mặt phẳng $k^2$ cùng một ma trận $A$ là một môđun trên $k[x]$: một đa thức $f$ tác động như $f(A)$. Các cột $k^2$ là một môđun trên vành $M_2(k)$ gồm mọi ma trận $2 \times 2$. Còn các quaternion tác động lên $\mathbb{R}^4$ bằng phép nhân từ bên trái. A4 đã xử lý hai môđun đầu, vì $\mathbb{Z}$ và $k[x]$ giao hoán. Hai môđun sau cần một vành trong đó $rs \neq sr$, và chúng cũng tự nhiên như hai môđun đầu.

::: figure fig:lmod-opening {fig=a6-lmod-opening width=0.95}
Bốn môđun. Từ trái sang phải: $\mathbb{Z}/12$ như một chiếc đồng hồ, với $5$ tác động như năm bước. Mặt phẳng $\mathbb{Q}^2$ với ma trận $\operatorname{diag}(1, 2)$, ma trận này giữ nguyên hai trục và biến vectơ $(1, 1)$ thành $(1, 2)$. Các cột $k^2$ với ma trận $E_{12}$ của $M_2(k)$, ma trận này biến $e_2$ thành $e_1$ và $e_1$ thành $0$. Các quaternion tác động lên $\mathbb{R}^4$, với $i$ biến $1 \mapsto i \mapsto -1$ và $j \mapsto k \mapsto -j$.
:::

Chương này định nghĩa môđun trên một vành bất kỳ và kiểm tra xem những sự kiện nào của A4 vẫn còn đúng. Chương bắt đầu với các nhóm abel, một không gian vectơ cùng một ma trận, và một không gian vectơ cùng hai ma trận giao hoán với nhau. Sau đó chương cho phép các vành ma trận, các đại số nhóm $k[G]$, các quaternion và đại số Weyl. Một môđun trên một vành như vậy có một phía, và vành đối $R^{\mathrm{op}}$ cho phép chuyển qua lại giữa môđun trái và môđun phải. Vành tự đồng cấu của một môđun đảo ngược thứ tự của các tích, biến một môđun tự do thành các ma trận, và tìm ra các hạng tử trực tiếp nhờ các phần tử lũy đẳng của nó. Các quiver cho ta những vành mà môđun trên chúng là những bức tranh gồm các không gian vectơ và các ma trận. Chương kết thúc với một điều bất ngờ: trên vành tự đồng cấu của một không gian vectơ có cơ sở đếm được, $R \cong R^2$, nên một môđun tự do không nhất thiết có hạng. Một gói Go ngắn tính tâm hóa tử của một danh sách ma trận và liệt kê các môđun con của một môđun hữu hạn, và các chương sau dùng gói này.

## Mục tiêu

Sau chương này, bạn có thể:

- chỉ ra các cấu trúc môđun trên một nhóm abel nhỏ, trên một không gian vectơ cùng một ma trận, và trên một không gian vectơ cùng hai ma trận giao hoán với nhau, và liệt kê các môđun con của chúng;
- kiểm tra xem một tác động cho trước là một môđun trái, một môđun phải hay một song môđun, và chuyển qua lại giữa các $R$-môđun phải và các $R^{\mathrm{op}}$-môđun trái;
- nói những kết quả nào của A4 đúng trên mọi vành, và cho ví dụ trong đó $\operatorname{Hom}_R(M, N)$ không là một môđun và $rM$ không là một môđun con;
- tính $\operatorname{End}_R(M)$ cho các môđun nhỏ, chứng minh $\operatorname{End}_R(R) \cong R^{\mathrm{op}}$ và $\operatorname{End}_R(R^n) \cong M_n(R^{\mathrm{op}})$, và tìm các hạng tử trực tiếp từ các phần tử lũy đẳng;
- mô tả một biểu diễn của một quiver như một môđun trên đại số đường đi của nó, và tách một biểu diễn của một mũi tên theo hạng;
- chứng minh rằng một vành có một ánh xạ tới một vành chia thì có số cơ sở bất biến, và viết ra đẳng cấu $R \cong R^2$ cho vành tự đồng cấu của một không gian có số chiều đếm được.

## Kiến thức cần có

Từ A4, bạn cần [[ring|vành]], [[ideal|iđêan]] và tâm của một vành (Chương 1), và iđêan tối đại (Chương 2). Bạn cũng cần toàn bộ Chương 8 về [[module|môđun]] trên một vành giao hoán: [[submodule|môđun con]], [[quotient-module|môđun thương]], [[module-homomorphism|đồng cấu]], [[module-direct-sum|tổng trực tiếp]] và [[free-module|môđun tự do]]. Từ A4, Chương 10, hoặc A2, Chương 7, bạn cần môđun $V_A$ của một ma trận. Từ A3, bạn cần nhóm và tác động của nhóm (Chương 4). Từ A1, bạn cần ma trận, hạng và bổ đề trao đổi.
