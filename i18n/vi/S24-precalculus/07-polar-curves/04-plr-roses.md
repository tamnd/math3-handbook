---
title: "Đường hoa hồng"
source: content/S24-precalculus/07-polar-curves/04-plr-roses.md
source_hash: "758021a0"
translator: agent
reviewed_by: ""
---

Phương trình $r = \cos 2\theta$ vẽ bốn cánh hoa, còn $r = \cos 3\theta$ chỉ vẽ ba. Trong mục này ta giải thích cách đếm đó, nhờ tính đối xứng và bán kính âm, và ta tìm diện tích một cánh hoa bằng cách cắt nó thành các hình quạt mỏng.

## Các phép thử đối xứng

Bảng giá trị của một đường cong trong tọa độ cực ngắn đi một nửa nếu ta biết trước một tính đối xứng.

::: proposition prop:plr-symmetry (Các phép thử đối xứng)
Cho $C$ là đường cong $r = f(\theta)$, trong đó $f$ xác định với mọi số thực $\theta$.

1. Nếu $f(-\theta) = f(\theta)$ với mọi $\theta$ thì $C$ đối xứng qua trục $x$.
2. Nếu $f(\pi - \theta) = f(\theta)$ với mọi $\theta$ thì $C$ đối xứng qua trục $y$.
3. Nếu $f(\theta + \pi) = f(\theta)$ với mọi $\theta$ thì $C$ đối xứng qua cực: phép quay nửa vòng quanh $O$ biến nó thành chính nó.
:::

::: proof
Điểm có tên $(r, \theta)$ là $(r\cos\theta, r\sin\theta)$. Ảnh đối xứng của nó qua trục $x$ là
$$ (r\cos\theta, -r\sin\theta) = \big(r\cos(-\theta), r\sin(-\theta)\big), $$
tức là điểm có tên $(r, -\theta)$. Nếu $f(-\theta) = f(\theta)$ thì ảnh đối xứng của điểm có tên $\big(f(\theta), \theta\big)$ có tên $\big(f(-\theta), -\theta\big)$, nên nó nằm trên $C$. Tương tự, ảnh đối xứng qua trục $y$ là $(-r\cos\theta, r\sin\theta)$, có tên $(r, \pi - \theta)$, và phép quay nửa vòng cho $(-r\cos\theta, -r\sin\theta)$, có tên $(r, \theta + \pi)$.
:::

Đường hình tim vượt qua phép thử thứ nhất, và đường tròn $r = 2\sin\theta$ vượt qua phép thử thứ hai.

::: pitfall pit:plr-tests (Một phép thử không đạt thì không chứng minh được gì)
Các phép thử là điều kiện đủ, không phải điều kiện cần, vì một điểm có những tên khác. Với $r = \sin 2\theta$, phép thử thứ nhất không đạt: $f(-\theta) = -f(\theta)$. Thế nhưng đường cong vẫn đối xứng qua trục $x$. Ảnh đối xứng của điểm có tên $(r, \theta)$ còn có tên $(-r, \pi - \theta)$, và $f(\pi - \theta) = \sin(2\pi - 2\theta) = -\sin 2\theta = -f(\theta)$. Vậy ảnh đối xứng của $\big(f(\theta), \theta\big)$ có tên $\big(f(\pi - \theta), \pi - \theta\big)$, một điểm của đường cong.
:::

## Đường hoa hồng

::: definition def:plr-rose (Đường hoa hồng)
Cho $k \ge 2$ là một số tự nhiên. Đường cong trong tọa độ cực $r = \cos k\theta$ được gọi là một **đường hoa hồng**, hay một đường hoa hồng với tham số $k$.
:::

Đường hoa hồng $r = \sin k\theta$ là cùng đường cong đó bị quay: $\sin k\theta = \cos\left(k\theta - \frac{\pi}{2}\right) = \cos k\left(\theta - \frac{\pi}{2k}\right)$, nên theo @prop:plr-turn nó là đường hoa hồng $r = \cos k\theta$ quay một góc $\frac{\pi}{2k}$. Còn $r = a\cos k\theta$ là cùng đường hoa hồng đó phóng to theo hệ số $|a|$.

@fig:plr-roses vẽ bốn đường hoa hồng. Giữa hai không điểm kề nhau của $\cos k\theta$, điểm rời cực, đi ra đến khoảng cách 1 rồi quay về. Cung mà nó vẽ là một cánh hoa. Các không điểm của $\cos k\theta$ là các góc $\frac{\pi}{2k} + \frac{j\pi}{k}$, cách nhau $\frac{\pi}{k}$, nên một vòng trọn $0 \le \theta < 2\pi$ bị cắt thành $2k$ khoảng, và mỗi khoảng vẽ một cánh hoa. Nhưng các hình vẽ chỉ cho thấy $2k$ cánh khi $k$ chẵn.

::: figure fig:plr-roses {fig=s24-plr-roses width=0.95}
Các đường hoa hồng $r = \cos k\theta$ với $k = 2, 3, 4, 5$. Với $k$ chẵn có $2k$ cánh, với $k$ lẻ chỉ có $k$ cánh. Các cung được vẽ khi $r < 0$ có màu đậm hơn. Với $k$ chẵn, chúng lấp đầy khoảng trống giữa các cánh khác. Với $k$ lẻ, chỉ vẽ $0 \le \theta \le \pi$, vì nửa vòng thứ hai vẽ lại đường hoa hồng.
:::

::: theorem thm:plr-petals (Số cánh hoa)
Đường hoa hồng $r = \cos k\theta$ có $2k$ cánh nếu $k$ chẵn và $k$ cánh nếu $k$ lẻ. Với $k$ lẻ, toàn bộ đường hoa hồng được vẽ đúng một lần khi $\theta$ chạy từ 0 đến $\pi$.
:::

::: proof
Với $j = 0, 1, \dots, 2k - 1$, gọi $I_j$ là khoảng các góc $\theta$ với $\frac{(2j - 1)\pi}{2k} < \theta < \frac{(2j + 1)\pi}{2k}$, có độ rộng $\frac{\pi}{k}$ và tâm $\frac{j\pi}{k}$. Trên $I_j$, góc $k\theta$ nằm giữa $j\pi - \frac{\pi}{2}$ và $j\pi + \frac{\pi}{2}$, nên $\cos k\theta$ khác 0 ở đó và cùng dấu với $\cos j\pi = (-1)^j$. Gọi $P_j$ là cánh hoa được vẽ khi $\theta$ thuộc $I_j$. Nó nằm trong một hình quạt có góc $\frac{\pi}{k}$ tại cực, và đầu cánh, ở khoảng cách 1, nằm ở chính giữa hình quạt đó.

Nếu $j$ chẵn thì $r > 0$ trên $I_j$, nên $P_j$ nằm trong hình quạt của các hướng $I_j$, với đầu cánh theo hướng $\frac{j\pi}{k}$. Nếu $j$ lẻ thì $r < 0$ trên $I_j$, nên $P_j$ nằm trong hình quạt đối diện, với đầu cánh theo hướng $\frac{j\pi}{k} + \pi = \frac{(j + k)\pi}{k}$.

Cho $k$ chẵn. Khi đó $j + k$ lẻ khi $j$ lẻ. Đầu của các cánh với $j$ chẵn chỉ theo các hướng $\frac{m\pi}{k}$ với $m$ chẵn, còn đầu của các cánh với $j$ lẻ chỉ theo các hướng $\frac{m\pi}{k}$ với $m$ lẻ. Vậy $2k$ đầu cánh chỉ theo $2k$ hướng khác nhau $\frac{m\pi}{k}$, $0 \le m < 2k$. Các hình quạt của chúng có độ rộng $\frac{\pi}{k}$ và có tâm cách nhau $\frac{\pi}{k}$, nên chúng không chồng lên nhau, và $2k$ cánh hoa là khác nhau.

Cho $k$ lẻ. Khi đó $\cos(k\theta + k\pi) = -\cos k\theta$, nên điểm có tên $\big(r(\theta + \pi), \theta + \pi\big)$ có tên $\big(-r(\theta), \theta + \pi\big)$, tức là điểm có tên $\big(r(\theta), \theta\big)$ theo @prop:plr-names. Vậy với $\pi \le \theta < 2\pi$, điểm lại chạy trên đường cong đã vẽ với $0 \le \theta < \pi$. Trên $[0, \pi)$ ta gặp các cánh $P_0, P_1, \dots, P_{k-1}$, không kể các đầu mút của các khoảng, và mẩu cuối của $[0, \pi)$ thuộc về $P_k$, cánh này vẽ lại $P_0$. Với $j < k$, các đầu cánh chỉ theo các hướng $\frac{m\pi}{k}$ với $m = j$ khi $j$ chẵn và $m = j + k$ khi $j$ lẻ, và các số $m$ này là $k$ số chẵn khác nhau giữa 0 và $2k$. Vậy $k$ đầu cánh chỉ theo $k$ hướng khác nhau, cách nhau $\frac{2\pi}{k}$, và có $k$ cánh hoa khác nhau.
:::

::: example ex:plr-rose3 (Vẽ đường hoa hồng ba cánh)
Với $r = \cos 3\theta$, bảng
$$ \begin{array}{c|ccccccc} \theta & 0 & \frac{\pi}{6} & \frac{\pi}{3} & \frac{\pi}{2} & \frac{2\pi}{3} & \frac{5\pi}{6} & \pi \\ \hline r & 1 & 0 & -1 & 0 & 1 & 0 & -1 \end{array} $$
cho thấy thứ tự. Đến $\frac{\pi}{6}$, điểm vẽ nửa trên của cánh hoa ở hướng 0. Đến $\frac{\pi}{2}$, với $r \le 0$, nó vẽ cánh hoa ở hướng $\frac{\pi}{3} + \pi = \frac{4\pi}{3}$. Đến $\frac{5\pi}{6}$, nó vẽ cánh hoa ở hướng $\frac{2\pi}{3}$, và mẩu cuối cùng, với $r < 0$, vẽ nửa dưới của cánh hoa ở hướng 0.
:::

## Diện tích một cánh hoa

Một hình quạt của một hình tròn có bán kính $r$ và góc $\Delta\theta$ có diện tích $\frac{1}{2}r^2\Delta\theta$, theo @prop:rad-arc-sector. Cắt các góc $0 \le \theta < 2\pi$ thành $N$ bước bằng nhau $\Delta\theta = \frac{2\pi}{N}$ tại các góc $\theta_i = \frac{2\pi i}{N}$. Trên mỗi bước, thay đường cong $r = f(\theta)$ bằng một hình quạt mỏng có bán kính $|f(\theta_i)|$, như trong @fig:plr-sectors. Tổng diện tích của chúng,
$$ S_N = \sum_{i = 0}^{N - 1} \frac{1}{2}f(\theta_i)^2\,\Delta\theta, $$
tiến gần diện tích mà đường cong quét qua khi $N$ lớn lên. N1 làm cho điều này chính xác và viết giới hạn đó dưới dạng tích phân $\int \frac{1}{2}r^2\,d\theta$. Với đường hoa hồng, các tổng thậm chí không thay đổi theo $N$.

::: figure fig:plr-sectors {fig=s24-plr-sectors width=0.45}
Cánh hoa của $r = \cos 2\theta$ với $-\frac{\pi}{4} \le \theta \le \frac{\pi}{4}$, được phủ bởi 12 hình quạt mỏng có góc $\frac{\pi}{24}$. Mỗi hình quạt có diện tích $\frac{1}{2}r^2\Delta\theta$, trong đó $r$ là bán kính của đường cong tại cạnh đầu tiên của hình quạt.
:::

::: proposition prop:plr-rose-area (Các tổng hình quạt của một đường hoa hồng)
Cho $k \ge 1$ và $N > 2k$ là các số tự nhiên. Với $f(\theta) = \cos k\theta$, tổng hình quạt là $S_N = \frac{\pi}{2}$.
:::

::: proof
Theo công thức nhân đôi, $\cos^2 k\theta_i = \frac{1}{2}(1 + \cos 2k\theta_i)$. Vậy
$$ S_N = \frac{1}{2} \cdot \frac{2\pi}{N} \sum_{i = 0}^{N - 1} \frac{1 + \cos 2k\theta_i}{2} = \frac{\pi}{2N}\left(N + \sum_{i = 0}^{N - 1} \cos\left(i \cdot \frac{4\pi k}{N}\right)\right). $$
Tổng cuối cùng là tổng của @thm:moivre-cos-sum với góc $\varphi = \frac{4\pi k}{N}$. Vì $0 < 2k < N$ nên số $\frac{\varphi}{2\pi} = \frac{2k}{N}$ không phải là số tự nhiên, nên định lý áp dụng được, và thừa số $\sin\frac{N\varphi}{2} = \sin 2\pi k$ của nó bằng 0. Vậy tổng bằng 0, và $S_N = \frac{\pi}{2N} \cdot N = \frac{\pi}{2}$.
:::

Vì mọi tổng hình quạt đều bằng $\frac{\pi}{2}$ nên giới hạn của chúng cũng vậy. Với $k$ chẵn, một vòng trọn vẽ mỗi cánh trong $2k$ cánh đúng một lần, nên các cánh có tổng diện tích $\frac{\pi}{2}$: một nửa hình tròn bán kính 1 chứa đường hoa hồng. Với $k$ lẻ, một vòng trọn vẽ mỗi cánh trong $k$ cánh hai lần, nên tổng diện tích của chúng là $\frac{\pi}{4}$. Trong cả hai trường hợp, một cánh hoa có diện tích $\frac{\pi}{4k}$.

::: check chk:plr-roses
1. Các đường $r = \cos 6\theta$, $r = \sin 7\theta$ và $r = 3\cos 2\theta$ có bao nhiêu cánh?
2. Đường $r = 1 + \sin\theta$ vượt qua những phép thử nào trong ba phép thử của @prop:plr-symmetry?
3. Tìm diện tích một cánh của $r = \cos 3\theta$, và của một cánh của $r = 2\cos 2\theta$.
4. Phải quay $r = \cos 3\theta$ một góc bao nhiêu để được $r = \sin 3\theta$?
:::
