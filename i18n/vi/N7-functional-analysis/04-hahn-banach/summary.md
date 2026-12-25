---
title: Tóm tắt
source: content/N7-functional-analysis/04-hahn-banach/summary.md
source_hash: "12532c82"
translator: agent
reviewed_by: ""
---

- Bài toán mở rộng tìm một phiếm hàm bị chặn trên $X$ mở rộng một phiếm hàm bị chặn $f$ trên một không gian con, với cùng chuẩn (@sec:hahn-examples). Trên mặt phẳng, mở rộng có thể duy nhất hoặc không, tùy theo chuẩn (@ex:hahn-plane). Giới hạn trên $c \subseteq \ell^\infty$ không có mở rộng hiển nhiên nào (@ex:hahn-limit).
- Một phiếm hàm dưới tuyến tính là dưới cộng tính và thuần nhất dương (@def:hahn-sublinear). Một bước mở rộng một phiếm hàm $f \le p$ thêm một chiều, với giá trị bất kỳ trong khoảng $[a, b]$ (@prop:hahn-one-step), và @alg:hahn-one-step tính khoảng này cho một $p$ đa diện. Bổ đề Zorn cho định lý Hahn-Banach, một mở rộng $F \le p$ lên toàn bộ $X$ (@thm:hahn-dominated). Một không gian khả li không cần tiên đề chọn (@prop:hahn-separable-case), và dạng phức suy ra từ dạng thực (@thm:hahn-complex).
- Mỗi phiếm hàm bị chặn trên một không gian con mở rộng được với cùng chuẩn, và mỗi $x_0 \ne 0$ có một phiếm hàm đạt chuẩn (@thm:hahn-norming). Vậy đối ngẫu tách điểm, và $\lVert x \rVert$ là giá trị lớn nhất của $|f(x)|$ với $\lVert f \rVert \le 1$ (@cor:hahn-separates-points). Khoảng cách tới một không gian con là một giá trị lớn nhất trên linh hóa tử của nó (@prop:hahn-distance). Các không gian con hữu hạn chiều thì bù được (@prop:hahn-finite-complemented), và một không gian có đối ngẫu khả li thì khả li (@prop:hahn-dual-separable).
- Song đối ngẫu $X^{**}$ là đối ngẫu của đối ngẫu, và phép nhúng chính tắc $J$ ánh xạ $X$ vào đó với $(J x)(f) = f(x)$ (@def:hahn-bidual). $J$ bảo toàn chuẩn (@prop:hahn-bidual-isometry). Nó là toàn ánh với $\ell^p$ khi $1 < p < \infty$, và không là toàn ánh với $c_0$, có song đối ngẫu là $\ell^\infty$ (@ex:hahn-bidual-c0). Bao đóng của $J(X)$ là một bổ sung đầy đủ của $X$.
- Phiếm hàm Minkowski $p_C$ của một tập lồi hút $C$ là dưới tuyến tính (@def:hahn-gauge, @prop:hahn-gauge). Với $C$ mở, $C = \{ p_C < 1 \}$. @alg:hahn-gauge tính cỡ của một đa giác lồi.
- Một tập lồi mở và một tập lồi rời nó nằm về hai phía của một siêu phẳng đóng (@thm:hahn-separation-open). Một tập lồi đóng và một tập lồi compact rời nó có thể tách ngặt (@thm:hahn-separation-strict), nên mỗi tập lồi đóng là giao của các nửa không gian đóng (@cor:hahn-closed-convex). Một không gian con trù mật không thể tách khỏi một điểm (@ex:hahn-dense-subspace). @alg:hahn-separate tìm một đường thẳng nằm giữa hai tập hữu hạn của mặt phẳng.
- Một giới hạn Banach là một phiếm hàm dương trên $\ell^\infty$ với $L(\mathbf{1}) = 1$ và bất biến qua phép dịch (@def:hahn-banach-limit). Giới hạn Banach tồn tại, và nằm giữa $\liminf$ và $\limsup$ (@thm:hahn-banach-limit-exists). Các số chính phương có giới hạn $0$ dưới mỗi giới hạn Banach (@ex:hahn-squares). Đối ngẫu của $\ell^\infty$ lớn hơn $\ell^1$ (@cor:hahn-ellinfty-dual).
- Trong $\mathbb{R}^n$, các định lý tách của tối ưu lồi suy ra từ các điểm gần nhất. Trong một không gian định chuẩn, chúng cần định lý Hahn-Banach, và một số định lý trong đó sai trong số chiều vô hạn.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $p_C$ | phiếm hàm Minkowski của một tập $C$, $p_C(x) = \inf \{ t > 0 : x \in tC \}$ | @sec:hahn-minkowski |
| $X^{**}$ | song đối ngẫu của một không gian định chuẩn $X$, tức đối ngẫu của đối ngẫu của nó | @sec:hahn-bidual |
| $J$ | phép nhúng chính tắc của một không gian định chuẩn $X$ vào song đối ngẫu của nó, $(Jx)(f) = f(x)$ | @sec:hahn-bidual |
