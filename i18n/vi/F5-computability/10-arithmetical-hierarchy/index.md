---
title: "Phân cấp số học"
source: content/F5-computability/10-arithmetical-hierarchy/index.md
source_hash: "51eb07e0"
translator: agent
reviewed_by: ""
---

Chương 9 đã chỉ ra rằng các tập c.e. được định nghĩa bởi một khối $\exists$ đứng trước một công thức bị chặn. Tập toàn phần $\mathrm{Tot}$ cần $\forall \exists$. Chương này đếm số lần luân phiên và xếp các tập vào các mức $\Sigma_n$ và $\Pi_n$. Một thang đo thứ hai đếm số bước nhảy mà một máy có lời sấm cần, và định lý Post chỉ ra rằng hai thang đo trùng nhau.

::: figure fig:ahier-opening {fig=f5-ahier-opening width=1.0}
Phân cấp số học. Mức $n$ chứa $\Sigma_n$ ở bên trái và $\Pi_n$ ở bên phải, còn $\Delta_n$, gồm các tập thuộc cả hai, nằm bên dưới chúng. Một đường đi lên từ mỗi lớp tới các lớp chứa nó. $K$ nằm ở $\Sigma_1$, $\mathrm{Tot}$ ở $\Pi_2$, $\mathrm{Fin}$ ở $\Sigma_2$ và $\mathrm{Cof}$ ở $\Sigma_3$.
:::

Bổ đề giới hạn mô tả các tập $\Delta_2$ bằng các dự đoán, và chân lý trong $\mathfrak{N}$ nằm trên mọi mức. Gói Go là `examples/F5/hier`.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa các quan hệ $\Sigma_n$, $\Pi_n$ và $\Delta_n$ và chứng minh các tính chất đóng của chúng;
- đặt $\mathrm{Tot}$, $\mathrm{Fin}$ và $\mathrm{Cof}$ vào phân cấp và chứng minh rằng $\mathrm{Tot}$ và $\mathrm{Fin}$ là đầy đủ;
- định nghĩa máy có lời sấm, tính khả quy Turing và bước nhảy;
- chứng minh định lý Post và suy ra rằng phân cấp là thực sự;
- chứng minh bổ đề giới hạn;
- chứng tỏ rằng chân lý không phải là số học.

## Kiến thức cần có

Từ F2 bạn cần các công thức bị chặn (@def:pa-delta-zero), dạng chuẩn tiền tố (@thm:fol-prenex), các tập định nghĩa được (@def:dfn-definable) và định lý Tarski (@thm:inc-tarski). Từ các Chương 1 đến 6 bạn cần hàm ghép cặp (@alg:rgm-pair), vị từ $T$ của Kleene (@def:murec-t-predicate) và định lý s-m-n (@thm:halt-smn). Từ các Chương 7 đến 9 bạn cần các phép quy dẫn (@def:rice-many-one), các tập c.e. (@thm:cenum-equivalent-forms) và các tập $\Sigma_1$ (@thm:ginc-ce-sigma-one).
