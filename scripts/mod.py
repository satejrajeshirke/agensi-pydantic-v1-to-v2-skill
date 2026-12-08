def migrate_line(line): return line.replace(".dict()", ".model_dump()").replace(".json()", ".model_dump_json()")
