---
title: "Tích cup và thành hệ lớp"
source: content/T6-class-field-theory/02-class-formations/index.md
source_hash: "4bb6981a"
translator: agent
reviewed_by: ""
---

Cho $L/K$ là một mở rộng Galois hữu hạn với nhóm $G$. Lý thuyết trường lớp mô tả nhóm đã abel hóa $G^{\mathrm{ab}}$ bằng một thương $C_K/N_{L/K}C_L$ của một môđun của trường cơ sở. Với một trường địa phương, môđun này là nhóm nhân, và với một trường số, nó là nhóm các lớp idele. Chương này chứng minh phần của lý thuyết chỉ thuộc về lý thuyết nhóm. Phần này như nhau với các trường địa phương và các trường toàn cục.

Công cụ là tích cup trên các nhóm Tate của Chương 1, ở mọi bậc. Định lý của Tate nói như sau. Giả sử với mỗi nhóm con $H$ ta có $H^1(H, C) = 0$ và $H^2(H, C)$ là nhóm cyclic cấp $\lvert H \rvert$, với một phần tử sinh tương thích $u$. Khi đó tích cup với $u$ là một đẳng cấu từ $\widehat{H}^q(G, \mathbb{Z})$ lên $\widehat{H}^{q+2}(G, C)$. Ở bậc $-2$ đây là một đẳng cấu $G^{\mathrm{ab}} \cong C^G/N_GC$.

Một thành hệ lớp gom các dữ kiện này cho mọi tầng của một nhóm profinite cùng một lúc. Các ánh xạ thuận nghịch của nó tương thích với các phép chiếu, các chuẩn, các đồng cấu chuyển và phép liên hợp. Các nhóm chuẩn của nó chỉ thấy mở rộng con abel lớn nhất. Các trường hữu hạn, với $G = \widehat{\mathbb{Z}}$ và $C = \mathbb{Z}$, là mô hình, và mọi dấu trong chương đều được kiểm tra trên chúng.

::: figure fig:clfm-formation {fig=t6-clfm-formation width=0.8}
Các trường $K_m$ của thành hệ lớp $(\widehat{\mathbb{Z}}, \mathbb{Z})$ với các ước $m$ của $12$. Một đoạn thẳng nối $K_m$ với $K_{mp}$ với một số nguyên tố $p$, và mang bậc $p$. Bên cạnh mỗi trường $K_m$ là nhóm $H^2(K_{12}/K_m)$, một nhóm cyclic cấp $12/m$, và bất biến $m/12$ của lớp cơ bản của nó.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tính các tích cup của các nhóm Tate ở các bậc thấp bằng các đối chu trình tường minh, và dùng các quy tắc của chúng: tính tự nhiên, các dấu với đồng cấu nối, tính kết hợp, tính giao hoán phân bậc, ánh xạ hạn chế và ánh xạ đối hạn chế;
- phát biểu và chứng minh định lý của Tate với môđun tách $C(u)$, và suy ra $G^{\mathrm{ab}} \cong C^G/N_GC$ từ định lý đó;
- kiểm tra các tiên đề của một thành hệ lớp, và tìm các lớp cơ bản và các bất biến của nó trong một tháp trường;
- định nghĩa ánh xạ thuận nghịch của một tầng chuẩn tắc, chứng minh rằng nó là một đẳng cấu, và tính nó bằng các đặc trưng;
- dùng bốn quy tắc của ánh xạ thuận nghịch và định lý giới hạn chuẩn để tìm các nhóm chuẩn.

## Kiến thức cần có

Bạn cần Chương 1. Đó là các nhóm Tate ở mọi bậc (@def:tcoh-tate, @prop:tcoh-agree) và dãy khớp dài (@thm:tcoh-long-exact). Đó cũng là phép dịch chuyển số chiều bằng các môđun cảm sinh (@prop:tcoh-shift, @prop:tcoh-induced-trivial), và ánh xạ hạn chế, ánh xạ đối hạn chế và đồng cấu chuyển (@prop:tcoh-cor-res, @thm:tcoh-transfer). Mục 2.3 dùng tính tuần hoàn của các nhóm cyclic (@thm:tcoh-periodic) và phép thử @thm:tcoh-vanishing.

Từ A10 bạn cần tích cup ở các bậc từ $0$ trở lên (@def:grco-cup), giải thức bar (@thm:grco-bar), nhóm đồng điều thứ nhất (@prop:grco-h1-homology) và các đặc trưng của một nhóm hữu hạn (@eq:grco-characters). Mục 2.4 dùng các môđun rời rạc trên một nhóm profinite (@def:grco-discrete) và tương ứng Galois cho các mở rộng vô hạn (@thm:igal-fundamental).

Ta giữ các quy ước của Chương 1. Một môđun $C$ được viết theo lối cộng, kể cả khi nó là nhóm nhân của một trường. Nhóm $\widehat{H}^{-2}(G, \mathbb{Z})$ là $G^{\mathrm{ab}}$ qua ánh xạ gửi $g - 1$ đến $g$, như trong @prop:grco-h1-homology.
