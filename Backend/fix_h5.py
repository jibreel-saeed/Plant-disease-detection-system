import h5py
import json

src = "models/final_compatible.h5"
dst = "models/final_compatible_clean.h5"

def strip_quantization(obj):
    if isinstance(obj, dict):
        obj.pop("quantization_config", None)
        for v in obj.values():
            strip_quantization(v)
    elif isinstance(obj, list):
        for item in obj:
            strip_quantization(item)

print("Opening:", src)
with h5py.File(src, "r") as f_in:
    with h5py.File(dst, "w") as f_out:
        # Copy structure and datasets
        def copy_group(name, obj_in):
            if isinstance(obj_in, h5py.Group):
                grp = f_out.require_group(name)
                for k, v in obj_in.attrs.items():
                    if k == "model_config":
                        try:
                            cfg = json.loads(v)
                            strip_quantization(cfg)
                            grp.attrs[k] = json.dumps(cfg)
                            print("  ✅ Stripped quantization_config in", name)
                        except Exception as e:
                            print("  ⚠️ Could not parse config:", e)
                            grp.attrs[k] = v
                    else:
                        grp.attrs[k] = v
            elif isinstance(obj_in, h5py.Dataset):
                f_out.create_dataset(name, data=obj_in[()], compression=obj_in.compression)
                for k, v in obj_in.attrs.items():
                    f_out[name].attrs[k] = v

        f_in.visititems(copy_group)

        # Copy root attrs
        for k, v in f_in.attrs.items():
            if k == "model_config":
                try:
                    cfg = json.loads(v)
                    strip_quantization(cfg)
                    f_out.attrs[k] = json.dumps(cfg)
                    print("  ✅ Stripped root model_config")
                except Exception as e:
                    print("  ⚠️ Could not parse root config:", e)
                    f_out.attrs[k] = v
            else:
                f_out.attrs[k] = v

print("✅ Saved clean file:", dst)